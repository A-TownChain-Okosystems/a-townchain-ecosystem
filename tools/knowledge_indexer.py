#!/usr/bin/env python3
"""ATC-KMS multi-repository source indexer.

The normative repository inventory is read from atc-standards. The indexer is
append-only: it never removes historical generated records or registry entries.
A failed/incomplete source scan aborts before any output is written.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
KMS = ROOT / "docs" / "knowledge-system"
GENERATED = KMS / "records" / "generated"
REGISTRY = KMS / "registry.json"
ORG = "A-TownChain-Okosystems"
REPO = os.environ.get("GITHUB_REPOSITORY", f"{ORG}/a-townchain-ecosystem")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
API = "https://api.github.com"
STANDARDS_REPO = f"{ORG}/atc-standards"
REPOSITORY_REGISTRY_PATH = "registry/repositories.yaml"
INDEXER_VERSION = "v1.1.0"
SOURCE_NAMES = {
    "README.md", "ARCHITECTURE.md", "CHANGELOG.md", "SECURITY.md",
    "CONTRIBUTING.md", "Cargo.toml", "package.json", "pyproject.toml",
    "go.mod", "Makefile", "CMakeLists.txt", ".atc-repository.yaml",
    "repository.yaml", "requirements.txt",
}
SOURCE_DIRS = ("docs/", "specs/", "standards/", "architecture/", "adrs/", "adr/")
NOW = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def api_get(url: str) -> tuple[Any, dict[str, str]]:
    if url.startswith("/"):
        url = API + url
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.netloc != "api.github.com":
        raise RuntimeError(f"Refusing unexpected API URL: {url}")
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "ATC-KMS-indexer",
    }
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=45) as response:
        payload = json.load(response)
        response_headers = {k.lower(): v for k, v in response.headers.items()}
    return payload, response_headers


def api_pages(path: str, params: dict[str, str] | None = None) -> list[dict[str, Any]]:
    query = urllib.parse.urlencode(params or {})
    url = API + path + (("?" + query) if query else "")
    result: list[dict[str, Any]] = []
    while url:
        batch, headers = api_get(url)
        if not isinstance(batch, list):
            raise RuntimeError(f"Expected paginated list from {url}")
        result.extend(batch)
        link = headers.get("link", "")
        next_url = None
        for part in link.split(","):
            match = re.match(r'\s*<([^>]+)>;\s*rel="([^"]+)"', part)
            if match and match.group(2) == "next":
                next_url = match.group(1)
                break
        url = next_url
    return result


def parse_repository_registry(text: str) -> list[dict[str, Any]]:
    """Parse the registry's documented inline repository records without PyYAML."""
    in_repositories = False
    rows: list[dict[str, Any]] = []
    for line in text.splitlines():
        if line.strip() == "repositories:":
            in_repositories = True
            continue
        if not in_repositories:
            continue
        if line and not line.startswith("  - {"):
            if not line.startswith(" "):
                break
            continue
        if not line.startswith("  - {"):
            continue
        fields = dict(re.findall(r"([A-Za-z_][A-Za-z0-9_]*):\s*('[^']*'|\"[^\"]*\"|[^,}]+)", line))
        clean = {k: v.strip().strip("'\"") for k, v in fields.items()}
        if "name" not in clean or clean.get("canonical") not in {"true", "false"}:
            raise RuntimeError(f"Invalid repository registry row: {line}")
        clean["canonical"] = clean["canonical"] == "true"
        clean["exempt"] = clean.get("exempt", "false") == "true"
        rows.append(clean)
    if not rows:
        raise RuntimeError("No repository entries found in normative registry")
    names = [row["name"] for row in rows]
    if len(names) != len(set(names)):
        raise RuntimeError("Duplicate repository names in normative registry")
    return rows


def stable_slug(value: str) -> str:
    normalized = re.sub(r"[^A-Z0-9]+", "-", value.upper()).strip("-") or "UNNAMED"
    digest = hashlib.sha256(value.encode("utf-8")).hexdigest()[:10].upper()
    return normalized[:54] + "-" + digest


def record(record_id: str, category: str, title: str, context: str,
           source_type: str, source_ref: str, commit: str, timestamp: str,
           content: str, tags: list[str], status: str = "active",
           blob_sha: str | None = None) -> dict[str, Any]:
    source = {"type": source_type, "ref": source_ref, "commit": commit}
    if blob_sha:
        source["blob"] = blob_sha
    return {
        "id": record_id,
        "timestamp": timestamp,
        "category": category,
        "title": title,
        "context": context,
        "priority": "P2",
        "status": status,
        "version": "v1.0.0",
        "source": source,
        "tags": sorted(set(tags)),
        "links": [],
        "content": content.strip(),
    }


def selected_source_path(path: str, evidence_path: str | None = None) -> bool:
    name = Path(path).name
    return (
        name in SOURCE_NAMES
        or path.startswith(SOURCE_DIRS)
        or (evidence_path is not None and path == evidence_path)
    )


def registry_payload() -> tuple[list[dict[str, Any]], str, str, str]:
    repo_meta, _ = api_get(f"/repos/{STANDARDS_REPO}")
    branch = repo_meta["default_branch"]
    commit_obj, _ = api_get(f"/repos/{STANDARDS_REPO}/commits/{branch}")
    commit_sha = commit_obj["sha"]
    registry_time = (commit_obj.get("commit", {}).get("committer", {}).get("date") or commit_obj.get("commit", {}).get("author", {}).get("date"))
    if not registry_time:
        raise RuntimeError("Standards registry commit has no timestamp")
    content_obj, _ = api_get(
        f"/repos/{STANDARDS_REPO}/contents/{REPOSITORY_REGISTRY_PATH}?ref={branch}"
    )
    raw = base64.b64decode(content_obj["content"]).decode("utf-8")
    rows = parse_repository_registry(raw)
    declared_count = re.search(r"^count:\s*(\d+)\s*$", raw, re.MULTILINE)
    if declared_count and int(declared_count.group(1)) != len(rows):
        raise RuntimeError(
            f"Repository registry count mismatch: {declared_count.group(1)} != {len(rows)}"
        )
    return rows, commit_sha, content_obj["sha"], registry_time


def repo_snapshot(name: str) -> tuple[str, str, list[dict[str, Any]]]:
    full_name = f"{ORG}/{name}"
    meta, _ = api_get(f"/repos/{full_name}")
    if meta.get("archived") and meta.get("default_branch") is None:
        raise RuntimeError(f"Archived repository has no default branch: {full_name}")
    branch = meta.get("default_branch")
    if not branch:
        raise RuntimeError(f"No default branch for {full_name}")
    commit_obj, _ = api_get(
        f"/repos/{full_name}/commits/{urllib.parse.quote(branch, safe='')}"
    )
    commit_sha = commit_obj["sha"]
    committed_at = (
        commit_obj.get("commit", {}).get("committer", {}).get("date")
        or commit_obj.get("commit", {}).get("author", {}).get("date")
    )
    if not committed_at:
        raise RuntimeError(f"No commit timestamp for {full_name}@{commit_sha}")
    tree_obj, _ = api_get(f"/repos/{full_name}/git/trees/{commit_sha}?recursive=1")
    if tree_obj.get("truncated"):
        raise RuntimeError(f"Truncated Git tree for {full_name}@{commit_sha}")
    entries = tree_obj.get("tree")
    if not isinstance(entries, list):
        raise RuntimeError(f"Missing Git tree entries for {full_name}@{commit_sha}")
    return commit_sha, committed_at, entries


def main() -> None:
    GENERATED.mkdir(parents=True, exist_ok=True)
    source_rows, registry_commit, registry_blob, registry_time = registry_payload()
    canonical = [r for r in source_rows if r["canonical"] and not r["exempt"]]
    if REPO.split("/", 1)[0] != ORG:
        raise RuntimeError(f"Unexpected organization for indexer target: {REPO}")

    records: list[dict[str, Any]] = []
    scanned: list[dict[str, str]] = []
    # Canonical repositories are indexed; migrated/frozen repositories remain
    # represented as aliases and are never scanned as duplicate implementations.
    for row in source_rows:
        name = row["name"]
        if not row["canonical"]:
            if row.get("migrated_to"):
                rid = "ATC-KMS-MIGRATION-" + stable_slug(name + "->" + row["migrated_to"] + "@" + registry_blob)
                records.append(record(
                    rid, "architecture", f"Migrated repository: {name}",
                    f"Non-canonical repository retained as a historical alias; canonical target is {row['migrated_to']}.",
                    "file",
                    f"https://github.com/{STANDARDS_REPO}/blob/{registry_commit}/{REPOSITORY_REGISTRY_PATH}",
                    registry_commit, registry_time,
                    f"Repository: {name}\nStatus: {row.get('status', 'unspecified')}\nMigrated to: {row['migrated_to']}\nRegistry blob SHA: {registry_blob}",
                    ["repository", "migration", "historical", "generated"],
                    "archived" if row.get("status") == "archived" else "deprecated",
                    blob_sha=registry_blob,
                ))

    for row in canonical:
        name = row["name"]
        if name == REPO.split("/", 1)[1]:
            commit_sha = os.environ.get("GITHUB_SHA", "")
            if not commit_sha:
                raise RuntimeError("GITHUB_SHA is required for the current repository snapshot")
            commit_obj, _ = api_get(f"/repos/{ORG}/{name}/commits/{commit_sha}")
            committed_at = (
                commit_obj.get("commit", {}).get("committer", {}).get("date")
                or commit_obj.get("commit", {}).get("author", {}).get("date")
            )
            tree_obj, _ = api_get(f"/repos/{ORG}/{name}/git/trees/{commit_sha}?recursive=1")
            if tree_obj.get("truncated"):
                raise RuntimeError(f"Truncated Git tree for {ORG}/{name}@{commit_sha}")
            entries = tree_obj.get("tree")
        else:
            commit_sha, committed_at, entries = repo_snapshot(name)
        if not committed_at:
            raise RuntimeError(f"No commit timestamp for {ORG}/{name}@{commit_sha}")
        scanned.append({"repository": f"{ORG}/{name}", "commit": commit_sha})
        repo_id = "ATC-KMS-REPOSITORY-" + stable_slug(name + "@" + commit_sha)
        records.append(record(
            repo_id, "project", f"Repository snapshot: {name}",
            f"Canonical repository snapshot from the normative repository registry.",
            "github", f"https://github.com/{ORG}/{name}/tree/{commit_sha}",
            commit_sha, committed_at,
            f"Repository: {ORG}/{name}\nCommit: {commit_sha}\nRegistry ID: {row.get('id', '')}\nDomain: {row.get('domain', '')}\nLayer: {row.get('layer', '')}\nCriticality: {row.get('criticality', '')}\nSecurity class: {row.get('security_class', '')}",
            ["repository", "canonical", "generated"],
        ))
        for entry in entries:
            path = entry.get("path", "")
            if entry.get("type") != "blob" or not (
                selected_source_path(path, row.get("evidence"))
            ):
                continue
            blob_sha = entry.get("sha", "")
            if not blob_sha:
                raise RuntimeError(f"Missing blob SHA: {ORG}/{name}/{path}")
            ref = f"https://github.com/{ORG}/{name}/blob/{commit_sha}/{path}"
            rid = "ATC-KMS-SOURCE-" + stable_slug(f"{name}/{path}@{blob_sha}")
            records.append(record(
                rid, "evidence", f"Source: {name}/{path}",
                f"Immutable source reference indexed from canonical repository {ORG}/{name}.",
                "file", ref, commit_sha, committed_at,
                f"Repository: {ORG}/{name}\nPath: {path}\nCommit: {commit_sha}\nBlob SHA: {blob_sha}\nSource URL: {ref}",
                ["source", "canonical", "generated"],
                blob_sha=blob_sha,
            ))

    # Keep mutable GitHub work-item snapshots scoped to this control-plane repo.
    for pr in api_pages(f"/repos/{REPO}/pulls", {"state": "all", "sort": "updated", "direction": "desc"}):
        number = pr["number"]
        updated = pr.get("updated_at") or pr.get("created_at") or NOW
        digest = hashlib.sha256((pr.get("html_url", "") + updated).encode()).hexdigest()[:10].upper()
        merged = bool(pr.get("merged_at"))
        status = "completed" if merged else ("archived" if pr["state"] == "closed" else "active")
        records.append(record(
            f"ATC-KMS-PR-{number}-{digest}", "change", f"PR #{number}: {pr['title']}",
            f"Pull request snapshot in {REPO}.", "pr", pr["html_url"], pr.get("head", {}).get("sha", ""),
            updated, "State: " + pr["state"] + "\\nMerged: " + str(merged) + "\\nDraft: " + str(bool(pr.get("draft"))) + "\\n\\n" + (pr.get("body") or "").strip(),
            ["github", "pull-request", "generated"], status,
        ))
    for issue in api_pages(f"/repos/{REPO}/issues", {"state": "all", "sort": "updated", "direction": "desc"}):
        if "pull_request" in issue:
            continue
        number = issue["number"]
        updated = issue.get("updated_at") or issue.get("created_at") or NOW
        digest = hashlib.sha256((issue.get("html_url", "") + updated).encode()).hexdigest()[:10].upper()
        status = "active" if issue["state"] == "open" else "archived"
        records.append(record(
            f"ATC-KMS-ISSUE-{number}-{digest}", "discussion", f"Issue #{number}: {issue['title']}",
            f"Issue snapshot in {REPO}.", "issue", issue["html_url"], os.environ.get("GITHUB_SHA", ""),
            updated, "State: " + issue["state"] + "\\n\\n" + (issue.get("body") or "").strip(),
            ["github", "issue", "generated"], status,
        ))

    # Validate the complete scan before touching the filesystem.
    ids = [r["id"] for r in records]
    if len(ids) != len(set(ids)):
        raise RuntimeError("Duplicate generated record IDs")
    for item in records:
        if not item["content"] or not item["source"]["ref"]:
            raise RuntimeError(f"Incomplete record: {item['id']}")

    # Append-only write: immutable IDs include the source commit/blob or update
    # timestamp. Existing records are never deleted or overwritten.
    existing_registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    old_entries = existing_registry.get("records", [])
    old_by_id = {entry["id"]: entry for entry in old_entries if "id" in entry}
    for item in sorted(records, key=lambda x: x["id"]):
        path = GENERATED / f"{item['id']}.json"
        serialized = json.dumps(item, indent=2, ensure_ascii=False) + "\n"
        if path.exists():
            if path.read_text(encoding="utf-8") != serialized:
                raise RuntimeError(f"Immutable record collision: {item['id']}")
        else:
            path.write_text(serialized, encoding="utf-8")
        old_by_id[item["id"]] = {
            "id": item["id"],
            "path": "records/generated/" + path.name,
            "managed_by": "atc-kms-indexer",
        }

    existing_registry["records"] = sorted(old_by_id.values(), key=lambda x: x["id"])
    existing_registry["last_updated"] = NOW
    existing_registry["indexer"] = {
        "name": "atc-kms-indexer",
        "version": INDEXER_VERSION,
        "generated_record_count": len(list(GENERATED.glob("*.json"))),
        "registry_source": f"https://github.com/{STANDARDS_REPO}/blob/{registry_commit}/{REPOSITORY_REGISTRY_PATH}",
        "registry_commit": registry_commit,
        "registry_blob_sha": registry_blob,
        "canonical_repository_count": len(canonical),
        "canonical_repositories": [f"{ORG}/{item['name']}" for item in canonical],
        "scanned_repositories": scanned,
    }
    temp_path = REGISTRY.with_suffix(".json.tmp")
    temp_path.write_text(json.dumps(existing_registry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temp_path.replace(REGISTRY)
    print(
        f"ATC-KMS indexed {len(records)} new/current immutable records across "
        f"{len(scanned)}/{len(canonical)} canonical repositories; "
        f"retained {len(old_entries)} historical registry entries."
    )


if __name__ == "__main__":
    main()
