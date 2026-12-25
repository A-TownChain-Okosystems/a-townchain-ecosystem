#!/usr/bin/env python3
"""Verify DELIVERY_REGISTRY evidence against GitHub Actions runs and artifact bytes.

This verifier is intentionally read-only. It never mutates registry status or
writes verification attestations. A successful check is evidence validation,
not permission to set a delivery to VERIFIED.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import sys
import urllib.error
import urllib.request
import zipfile
from urllib.parse import urlparse
from pathlib import Path
from typing import Any

SHA1_RE = re.compile(r"^[0-9a-fA-F]{40}$")
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")
DEFAULT_API = os.environ.get("GITHUB_API_URL", "https://api.github.com").rstrip(" /")


class VerificationError(RuntimeError):
    """Raised when GitHub evidence cannot be independently verified."""


class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Never forward the GitHub bearer token to a different redirect host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected and urlparse(req.full_url).netloc.lower() != urlparse(newurl).netloc.lower():
            redirected.remove_header("Authorization")
            redirected.remove_header("authorization")
        return redirected


class GitHubClient:
    def __init__(self, token: str, api_url: str = DEFAULT_API, timeout: int = 30):
        if not token:
            raise VerificationError("GITHUB_TOKEN is required when evidence records exist")
        self.token = token
        self.api_url = api_url
        self.timeout = timeout

    def _open(self, url: str) -> bytes:
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {self.token}",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "ATC-Evidence-Verifier/1.0",
            },
        )
        try:
            opener = urllib.request.build_opener(SafeRedirectHandler())
            with opener.open(request, timeout=self.timeout) as response:
                return response.read()
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
            raise VerificationError(f"GitHub API request failed for {url}: {exc}") from exc

    def get_json(self, path: str) -> dict[str, Any]:
        try:
            value = json.loads(self._open(f"{self.api_url}{path}"))
        except json.JSONDecodeError as exc:
            raise VerificationError(f"GitHub API returned invalid JSON for {path}") from exc
        if not isinstance(value, dict):
            raise VerificationError(f"GitHub API returned a non-object for {path}")
        return value

    def get_bytes(self, path: str) -> bytes:
        return self._open(f"{self.api_url}{path}")


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def verify_record(record: dict[str, Any], client: GitHubClient) -> list[str]:
    """Verify one evidence record and return its verified artifact identifiers."""
    owner = record.get("owner", {})
    source = record.get("source", {})
    run_ref = record.get("run", {})
    repo = owner.get("repository")
    _require(isinstance(repo, str) and re.fullmatch(r"[^/]+/[^/]+", repo) is not None,
             "owner.repository is missing or malformed")
    _require(run_ref.get("repository") == repo, "run.repository does not match owner.repository")

    run_id = run_ref.get("run_id")
    attempt = run_ref.get("run_attempt")
    workflow_id = run_ref.get("workflow_id")
    workflow_path = run_ref.get("workflow_path")
    tested_sha = run_ref.get("tested_sha")
    _require(isinstance(run_id, int) and run_id > 0, "run.run_id must be a positive integer")
    _require(isinstance(attempt, int) and attempt > 0, "run.run_attempt must be a positive integer")
    _require(isinstance(workflow_id, int) and workflow_id > 0, "run.workflow_id must be a positive integer")
    _require(isinstance(workflow_path, str) and workflow_path.startswith(".github/workflows/"),
             "run.workflow_path must be a repository workflow path")
    _require(isinstance(tested_sha, str) and SHA1_RE.fullmatch(tested_sha) is not None,
             "run.tested_sha is not a valid commit SHA")
    _require(source.get("commit_sha") == tested_sha, "source.commit_sha differs from run.tested_sha")
    _require(SHA1_RE.fullmatch(str(source.get("tree_sha", ""))) is not None,
             "source.tree_sha is invalid")

    base = f"/repos/{repo}"
    workflow = client.get_json(f"{base}/actions/workflows/{workflow_id}")
    _require(workflow.get("id") == workflow_id, "GitHub workflow ID does not match evidence")
    _require(workflow.get("path") == workflow_path, "GitHub workflow path does not match evidence")
    _require(workflow.get("name") == run_ref.get("workflow"), "GitHub workflow name does not match ledger workflow identity")

    run = client.get_json(f"{base}/actions/runs/{run_id}/attempts/{attempt}")
    _require(run.get("id") == run_id, "GitHub workflow run ID does not match evidence")
    _require(run.get("run_attempt") == attempt, "GitHub run attempt does not match evidence")
    _require(run.get("workflow_id") == workflow_id, "workflow run references a different workflow ID")
    _require(run.get("path") == workflow_path, "workflow run path does not match evidence")
    repository = run.get("repository") or {}
    _require(repository.get("full_name", "").lower() == repo.lower(),
             "workflow run belongs to a different repository")
    run_head_sha = run.get("head_sha", "").lower()
    commit_info = client.get_json(f"{base}/commits/{tested_sha}")
    _require(commit_info.get("sha", "").lower() == tested_sha.lower(),
             "GitHub commit lookup returned a different tested SHA")
    actual_tree_sha = (((commit_info.get("commit") or {}).get("tree") or {}).get("sha") or "").lower()
    _require(actual_tree_sha == source.get("tree_sha", "").lower(),
             "source.tree_sha differs from the GitHub commit tree SHA")
    if run_ref.get("event") != "pull_request":
        _require(run_head_sha == tested_sha.lower(),
                 "GitHub workflow run head_sha differs from tested_sha")
    _require(run.get("conclusion") == "success", "GitHub workflow run conclusion is not success")
    _require(run_ref.get("conclusion") == "success", "declared run conclusion is not success")
    if run_ref.get("event"):
        _require(run.get("event") == run_ref["event"], "GitHub workflow event differs from evidence")
    event = run_ref.get("event")
    declared_ref = run_ref.get("ref")
    if event != "pull_request" and isinstance(declared_ref, str) and declared_ref.startswith("refs/heads/"):
        _require(run.get("head_branch") == declared_ref.removeprefix("refs/heads/"),
                 "GitHub workflow branch differs from declared ref")
    if event == "pull_request":
        head_sha = source.get("head_sha", "")
        base_sha = source.get("base_sha", "")
        _require(SHA1_RE.fullmatch(str(head_sha)) is not None,
                 "pull_request evidence requires source.head_sha")
        _require(SHA1_RE.fullmatch(str(base_sha)) is not None,
                 "pull_request evidence requires source.base_sha")
        _require(run_head_sha == head_sha.lower(),
                 "GitHub workflow run head_sha differs from source.head_sha")
        pull_requests = run.get("pull_requests") or []
        _require(len(pull_requests) == 1, "PR evidence must resolve to exactly one associated pull request")
        number = pull_requests[0].get("number")
        _require(isinstance(number, int) and number > 0, "workflow PR reference has no valid number")
        _require(declared_ref == f"refs/pull/{number}/merge",
                 "PR workflow ref is not the expected synthetic merge ref")
        if tested_sha.lower() != head_sha.lower():
            _require(source.get("merge_commit_sha", "").lower() == tested_sha.lower(),
                     "synthetic tested_sha must be recorded as source.merge_commit_sha")
            parents = [p.get("sha", "").lower() for p in commit_info.get("parents", [])]
            _require(len(parents) == 2 and set(parents) == {base_sha.lower(), head_sha.lower()},
                     "synthetic merge commit parents do not match source.base_sha and source.head_sha")

    artifacts = record.get("artifacts")
    _require(isinstance(artifacts, list) and len(artifacts) > 0,
             "evidence record must reference at least one artifact")
    verified = []
    for item in artifacts:
        artifact_id = item.get("artifact_id")
        expected_name = item.get("name")
        expected_sha = item.get("sha256")
        manifest_path = item.get("binding_manifest_path")
        _require(isinstance(artifact_id, int) and artifact_id > 0, "artifact_id is invalid")
        _require(isinstance(expected_name, str) and expected_name, "artifact name is missing")
        _require(isinstance(manifest_path, str) and manifest_path and not manifest_path.startswith("/") and ".." not in manifest_path.split("/"),
                 "artifact binding_manifest_path is missing or unsafe")
        _require(isinstance(expected_sha, str) and SHA256_RE.fullmatch(expected_sha) is not None,
                 "artifact SHA-256 is missing or malformed")

        metadata = client.get_json(f"{base}/actions/artifacts/{artifact_id}")
        _require(metadata.get("id") == artifact_id, "GitHub artifact ID does not match evidence")
        _require(metadata.get("name") == expected_name, "GitHub artifact name does not match evidence")
        _require(metadata.get("expired") is False, "GitHub artifact is expired")
        workflow_run = metadata.get("workflow_run") or {}
        _require(workflow_run.get("id") == run_id, "artifact belongs to a different workflow run")
        _require(workflow_run.get("head_sha", "").lower() == run_head_sha,
                 "artifact workflow_run head SHA differs from GitHub run head_sha")
        api_digest = metadata.get("digest")
        _require(isinstance(api_digest, str) and api_digest.startswith("sha256:"),
                 "GitHub artifact API does not expose a SHA-256 digest")
        api_sha = api_digest.removeprefix("sha256:").lower()
        _require(SHA256_RE.fullmatch(api_sha) is not None, "GitHub artifact API digest is malformed")
        _require(api_sha == expected_sha.lower(), "declared artifact digest differs from GitHub API digest")

        archive = client.get_bytes(f"{base}/actions/artifacts/{artifact_id}/zip")
        actual_sha = hashlib.sha256(archive).hexdigest()
        _require(actual_sha == expected_sha.lower(),
                 "downloaded artifact ZIP SHA-256 differs from evidence and GitHub API digest")
        try:
            with zipfile.ZipFile(io.BytesIO(archive)) as archive_zip:
                _require(manifest_path in archive_zip.namelist(),
                         "artifact binding manifest is missing from ZIP")
                manifest_info = archive_zip.getinfo(manifest_path)
                _require(manifest_info.file_size <= 1024 * 1024,
                         "artifact binding manifest exceeds the 1 MiB limit")
                manifest = json.loads(archive_zip.read(manifest_path))
        except (zipfile.BadZipFile, KeyError, json.JSONDecodeError) as exc:
            raise VerificationError(f"artifact binding manifest cannot be read: {exc}") from exc
        _require(isinstance(manifest, dict), "artifact binding manifest must be a JSON object")
        expected_manifest = {
            "manifest_version": "1.0.0",
            "repository": repo,
            "workflow_id": workflow_id,
            "workflow_path": workflow_path,
            "run_id": run_id,
            "run_attempt": attempt,
            "tested_sha": tested_sha,
            "source_commit_sha": source.get("commit_sha"),
            "source_tree_sha": source.get("tree_sha"),
        }
        if event == "pull_request":
            expected_manifest.update({
                "source_head_sha": source.get("head_sha"),
                "source_base_sha": source.get("base_sha"),
                "source_merge_commit_sha": source.get("merge_commit_sha"),
            })
        for field, expected_value in expected_manifest.items():
            _require(manifest.get(field) == expected_value,
                     f"artifact binding manifest field {field} does not match the evidence record")
        verified.append(f"{artifact_id}:{actual_sha}")
    return verified


def verify_registry(document: dict[str, Any], client: GitHubClient) -> list[str]:
    records = document.get("evidence_records", [])
    _require(isinstance(records, list), "evidence_records must be an array")
    results = []
    for index, record in enumerate(records):
        _require(isinstance(record, dict), f"evidence_records[{index}] must be an object")
        try:
            artifacts = verify_record(record, client)
        except VerificationError as exc:
            raise VerificationError(f"evidence_records[{index}]: {exc}") from exc
        results.append(f"record[{index}] {record.get('kind')}: verified {', '.join(artifacts)}")
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", default="control-plane/DELIVERY_REGISTRY.json")
    args = parser.parse_args()
    try:
        document = json.loads(Path(args.registry).read_text(encoding="utf-8"))
        if not isinstance(document, dict):
            raise VerificationError("registry root must be a JSON object")
        records = document.get("evidence_records", [])
        if not records:
            print("PASS: no evidence records to resolve; no verification attestation emitted")
            return 0
        client = GitHubClient(os.environ.get("GITHUB_TOKEN", ""))
        results = verify_registry(document, client)
    except (OSError, json.JSONDecodeError, VerificationError) as exc:
        print(f"FAIL-CLOSED: {exc}", file=sys.stderr)
        return 1
    for result in results:
        print(f"PASS: {result}")
    print(f"PASS: independently verified {len(results)} evidence record(s); registry status was not modified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
