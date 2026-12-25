"""Tests for the read-only GitHub Actions evidence verifier."""
import hashlib
import io
import json
import unittest
import zipfile

from tools.verify_evidence_runs import VerificationError, verify_record


REPOSITORY = "A-TownChain-Okosystems/example"
MANIFEST_PATH = "evidence/binding-manifest.json"


def make_archive(overrides=None):
    manifest = {
        "manifest_version": "1.0.0",
        "repository": REPOSITORY,
        "workflow_id": 10,
        "workflow_path": ".github/workflows/ci.yml",
        "run_id": 20,
        "run_attempt": 2,
        "tested_sha": "a" * 40,
        "source_commit_sha": "a" * 40,
        "source_tree_sha": "b" * 40,
    }
    manifest.update(overrides or {})
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(MANIFEST_PATH, json.dumps(manifest, sort_keys=True))
    return buffer.getvalue()


class FakeGitHub:
    def __init__(self, run=None, workflow=None, artifact=None, archive=None, commit=None):
        self.run = run or {
            "id": 20, "run_attempt": 2, "workflow_id": 10,
            "path": ".github/workflows/ci.yml", "name": "Test CI",
            "repository": {"full_name": REPOSITORY},
            "head_sha": "a" * 40, "conclusion": "success", "event": "push",
            "head_branch": "main",
        }
        self.workflow = workflow or {
            "id": 10, "path": ".github/workflows/ci.yml", "name": "Test CI"
        }
        self.archive = archive if archive is not None else make_archive()
        self.artifact = artifact or {
            "id": 30, "name": "evidence", "expired": False,
            "digest": "sha256:" + hashlib.sha256(self.archive).hexdigest(),
            "workflow_run": {"id": 20, "head_sha": self.run.get("head_sha", "a" * 40)},
        }
        self.commit = commit or {
            "sha": "a" * 40, "commit": {"tree": {"sha": "b" * 40}}, "parents": []
        }

    def get_json(self, path):
        if path.endswith("/actions/workflows/10"):
            return self.workflow
        if "/commits/" in path:
            requested_sha = path.rsplit("/", 1)[-1]
            if requested_sha == self.commit.get("sha"):
                return self.commit
            raise AssertionError(f"unexpected commit SHA: {requested_sha}")
        if path.endswith("/actions/runs/20/attempts/2"):
            return self.run
        if path.endswith("/actions/artifacts/30"):
            return self.artifact
        raise AssertionError(f"unexpected API path: {path}")

    def get_bytes(self, path):
        if path.endswith("/actions/artifacts/30/zip"):
            return self.archive
        raise AssertionError(f"unexpected download path: {path}")


def fixture(archive=None):
    archive = archive if archive is not None else make_archive()
    return {
        "kind": "TEST_STABILITY",
        "owner": {"repository": REPOSITORY},
        "source": {"commit_sha": "a" * 40, "tree_sha": "b" * 40},
        "run": {
            "repository": REPOSITORY,
            "workflow": "Test CI", "workflow_id": 10,
            "workflow_path": ".github/workflows/ci.yml",
            "run_id": 20, "run_attempt": 2,
            "tested_sha": "a" * 40, "conclusion": "success",
            "event": "push", "ref": "refs/heads/main",
        },
        "artifacts": [{
            "artifact_id": 30, "name": "evidence",
            "sha256": hashlib.sha256(archive).hexdigest(),
            "binding_manifest_path": MANIFEST_PATH,
        }],
    }


class EvidenceVerifierTests(unittest.TestCase):
    def test_valid_run_and_artifact_are_verified(self):
        self.assertEqual(1, len(verify_record(fixture(), FakeGitHub())))

    def test_wrong_workflow_path_fails(self):
        fake = FakeGitHub(workflow={"id": 10, "path": ".github/workflows/other.yml"})
        with self.assertRaisesRegex(VerificationError, "workflow path"):
            verify_record(fixture(), fake)

    def test_wrong_attempt_fails(self):
        fake = FakeGitHub(run={"id": 20, "run_attempt": 1})
        with self.assertRaisesRegex(VerificationError, "attempt"):
            verify_record(fixture(), fake)

    def test_failed_run_fails(self):
        run = FakeGitHub().run | {"conclusion": "failure"}
        with self.assertRaisesRegex(VerificationError, "not success"):
            verify_record(fixture(), FakeGitHub(run=run))

    def test_artifact_from_other_run_fails(self):
        artifact = FakeGitHub().artifact | {"workflow_run": {"id": 999, "head_sha": "a" * 40}}
        with self.assertRaisesRegex(VerificationError, "different workflow run"):
            verify_record(fixture(), FakeGitHub(artifact=artifact))

    def test_api_digest_mismatch_fails(self):
        artifact = FakeGitHub().artifact | {"digest": "sha256:" + "0" * 64}
        with self.assertRaisesRegex(VerificationError, "differs from GitHub API"):
            verify_record(fixture(), FakeGitHub(artifact=artifact))

    def test_downloaded_bytes_mismatch_fails(self):
        expected = fixture()
        expected_digest = expected["artifacts"][0]["sha256"]
        artifact = FakeGitHub().artifact | {"digest": "sha256:" + expected_digest}
        with self.assertRaisesRegex(VerificationError, "downloaded artifact ZIP"):
            verify_record(expected, FakeGitHub(artifact=artifact, archive=b"tampered"))

    def test_missing_api_digest_fails_closed(self):
        artifact = FakeGitHub().artifact | {"digest": None}
        with self.assertRaisesRegex(VerificationError, "does not expose"):
            verify_record(fixture(), FakeGitHub(artifact=artifact))

    def test_push_ref_mismatch_fails(self):
        record = fixture()
        record["run"]["ref"] = "refs/heads/release"
        with self.assertRaisesRegex(VerificationError, "branch differs"):
            verify_record(record, FakeGitHub())

    def test_commit_tree_sha_mismatch_fails(self):
        commit = FakeGitHub().commit | {"commit": {"tree": {"sha": "f" * 40}}}
        with self.assertRaisesRegex(VerificationError, "tree SHA"):
            verify_record(fixture(), FakeGitHub(commit=commit))

    def test_manifest_attempt_mismatch_fails(self):
        archive = make_archive({"run_attempt": 1})
        with self.assertRaisesRegex(VerificationError, "run_attempt"):
            verify_record(fixture(archive), FakeGitHub(archive=archive))

    def test_pull_request_synthetic_merge_is_verified_by_parent_shas(self):
        archive = make_archive({
            "tested_sha": "d" * 40,
            "source_commit_sha": "d" * 40,
            "source_head_sha": "c" * 40,
            "source_base_sha": "b" * 40,
            "source_merge_commit_sha": "d" * 40,
        })
        record = fixture(archive)
        record["source"].update({
            "commit_sha": "d" * 40, "head_sha": "c" * 40,
            "base_sha": "b" * 40, "merge_commit_sha": "d" * 40,
        })
        record["run"].update({
            "tested_sha": "d" * 40, "event": "pull_request",
            "ref": "refs/pull/7/merge",
        })
        run = FakeGitHub().run | {
            "head_sha": "c" * 40, "event": "pull_request",
            "pull_requests": [{"number": 7}],
        }
        commit = {
            "sha": "d" * 40, "commit": {"tree": {"sha": "b" * 40}},
            "parents": [{"sha": "b" * 40}, {"sha": "c" * 40}],
        }
        self.assertEqual(1, len(verify_record(record, FakeGitHub(run=run, archive=archive, commit=commit))))

    def test_pull_request_head_sha_mismatch_fails(self):
        record = fixture()
        record["source"].update({"head_sha": "d" * 40, "base_sha": "b" * 40})
        record["run"].update({"event": "pull_request", "ref": "refs/pull/7/merge"})
        run = FakeGitHub().run | {"event": "pull_request", "pull_requests": [{"number": 7}]}
        with self.assertRaisesRegex(VerificationError, "source.head_sha"):
            verify_record(record, FakeGitHub(run=run))

    def test_pull_request_wrong_ref_fails(self):
        record = fixture()
        record["source"].update({"head_sha": "c" * 40, "base_sha": "b" * 40})
        record["run"].update({"event": "pull_request", "ref": "refs/pull/8/merge"})
        run = FakeGitHub().run | {
            "head_sha": "c" * 40, "event": "pull_request",
            "pull_requests": [{"number": 7}],
        }
        with self.assertRaisesRegex(VerificationError, "synthetic merge ref"):
            verify_record(record, FakeGitHub(run=run))

    def test_synthetic_merge_with_wrong_parents_fails(self):
        archive = make_archive({
            "tested_sha": "d" * 40, "source_commit_sha": "d" * 40,
            "source_head_sha": "c" * 40, "source_base_sha": "b" * 40,
            "source_merge_commit_sha": "d" * 40,
        })
        record = fixture(archive)
        record["source"].update({
            "commit_sha": "d" * 40, "head_sha": "c" * 40,
            "base_sha": "b" * 40, "merge_commit_sha": "d" * 40,
        })
        record["run"].update({
            "tested_sha": "d" * 40, "event": "pull_request",
            "ref": "refs/pull/7/merge",
        })
        run = FakeGitHub().run | {
            "head_sha": "c" * 40, "event": "pull_request",
            "pull_requests": [{"number": 7}],
        }
        commit = {
            "sha": "d" * 40, "commit": {"tree": {"sha": "b" * 40}},
            "parents": [{"sha": "e" * 40}, {"sha": "c" * 40}],
        }
        with self.assertRaisesRegex(VerificationError, "parents do not match"):
            verify_record(record, FakeGitHub(run=run, archive=archive, commit=commit))


if __name__ == "__main__":
    unittest.main()
