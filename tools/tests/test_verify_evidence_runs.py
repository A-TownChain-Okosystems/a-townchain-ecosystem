"""Tests for the read-only GitHub Actions evidence verifier."""
import unittest

from tools.verify_evidence_runs import VerificationError, verify_record, verify_registry


class FakeGitHub:
    def __init__(self, run=None, workflow=None, artifact=None, archive=b"artifact"):
        self.run = run or {
            "id": 20, "run_attempt": 2, "workflow_id": 10,
            "path": ".github/workflows/ci.yml", "name": "Test CI",
            "repository": {"full_name": "A-TownChain-Okosystems/example"},
            "head_sha": "a" * 40, "name": "Test CI", "conclusion": "success", "event": "push",
            "head_branch": "main",
        }
        self.workflow = workflow or {"id": 10, "path": ".github/workflows/ci.yml", "name": "Test CI"}
        self.artifact = artifact or {
            "id": 30, "name": "evidence", "expired": False,
            "digest": __import__("hashlib").sha256(archive).hexdigest().join(("sha256:", "")),
            "workflow_run": {"id": 20, "head_sha": "a" * 40},
        }
        self.archive = archive

    def get_json(self, path):
        if path.endswith("/actions/workflows/10"):
            return self.workflow
        if path.endswith("/actions/runs/20/attempts/2"):
            return self.run
        if path.endswith("/actions/artifacts/30"):
            return self.artifact
        if path.endswith("/pulls/7"):
            return {"head": {"sha": "c" * 40}, "merge_commit_sha": "a" * 40}
        raise AssertionError(f"unexpected API path: {path}")

    def get_bytes(self, path):
        if path.endswith("/actions/artifacts/30/zip"):
            return self.archive
        raise AssertionError(f"unexpected download path: {path}")


def fixture():
    import hashlib
    archive = b"artifact"
    return {
        "kind": "TEST_STABILITY",
        "owner": {"repository": "A-TownChain-Okosystems/example"},
        "source": {"commit_sha": "a" * 40, "tree_sha": "b" * 40},
        "run": {
            "repository": "A-TownChain-Okosystems/example",
            "workflow": "Test CI", "workflow_id": 10,
            "workflow_path": ".github/workflows/ci.yml",
            "run_id": 20, "run_attempt": 2,
            "tested_sha": "a" * 40, "conclusion": "success",
            "event": "push", "ref": "refs/heads/main",
        },
        "artifacts": [{
            "artifact_id": 30, "name": "evidence",
            "sha256": hashlib.sha256(archive).hexdigest(),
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
        with self.assertRaisesRegex(VerificationError, "downloaded artifact ZIP"):
            verify_record(fixture(), FakeGitHub(archive=b"tampered"))

    def test_missing_api_digest_fails_closed(self):
        artifact = FakeGitHub().artifact | {"digest": None}
        with self.assertRaisesRegex(VerificationError, "does not expose"):
            verify_record(fixture(), FakeGitHub(artifact=artifact))

    def test_push_ref_mismatch_fails(self):
        record = fixture()
        record["run"]["ref"] = "refs/heads/release"
        with self.assertRaisesRegex(VerificationError, "branch differs"):
            verify_record(record, FakeGitHub())


if __name__ == "__main__":
    unittest.main()
