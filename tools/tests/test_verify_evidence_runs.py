"""Tests for the read-only GitHub Actions evidence verifier."""
import unittest

from tools.verify_evidence_runs import VerificationError, verify_record, verify_registry


class FakeGitHub:
    def __init__(self, run=None, workflow=None, artifact=None, archive=b"artifact", commit=None):
        self.run = run or {
            "id": 20, "run_attempt": 2, "workflow_id": 10,
            "path": ".github/workflows/ci.yml",
            "repository": {"full_name": "A-TownChain-Okosystems/example"},
            "head_sha": "a" * 40, "conclusion": "success", "event": "push",
            "head_branch": "main",
        }
        self.workflow = workflow or {"id": 10, "path": ".github/workflows/ci.yml", "name": "Test CI"}
        self.artifact = artifact or {
            "id": 30, "name": "evidence", "expired": False,
            "digest": "sha256:" + __import__("hashlib").sha256(archive).hexdigest(),
            "workflow_run": {"id": 20, "head_sha": self.run.get("head_sha", "a" * 40)},
        }
        self.archive = archive
        self.commit = commit or {
            "sha": "a" * 40, "commit": {"tree": {"sha": "b" * 40}}, "parents": []
        }

    def get_json(self, path):
        if path.endswith("/actions/workflows/10"):
            return self.workflow
        if path.endswith("/commits/" + "a" * 40):
            return self.commit
        if path.endswith("/actions/runs/20/attempts/2"):
            return self.run
        if path.endswith("/actions/artifacts/30"):
            return self.artifact
        if path.endswith("/commits/" + "a" * 40):
            return {"sha": "a" * 40, "parents": [{"sha": "b" * 40}, {"sha": "c" * 40}]}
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

    def test_commit_tree_sha_mismatch_fails(self):
        commit = FakeGitHub().commit | {"commit": {"tree": {"sha": "f" * 40}}}
        with self.assertRaisesRegex(VerificationError, "tree SHA"):
            verify_record(fixture(), FakeGitHub(commit=commit))

    def test_pull_request_head_and_merge_shas_are_distinct_and_verified(self):
        record = fixture()
        record["source"]["head_sha"] = "c" * 40
        record["source"]["base_sha"] = "b" * 40
        record["source"]["merge_commit_sha"] = "a" * 40
        record["run"]["event"] = "pull_request"
        record["run"]["ref"] = "refs/pull/7/merge"
        run = FakeGitHub().run | {"head_sha": "c" * 40, "pull_requests": [{"number": 7}]}
        commit = {"sha": "a" * 40, "commit": {"tree": {"sha": "b" * 40}},
                  "parents": [{"sha": "b" * 40}, {"sha": "c" * 40}]}
        self.assertEqual(1, len(verify_record(record, FakeGitHub(run=run, commit=commit))))

    def test_pull_request_head_sha_mismatch_fails(self):
        record = fixture()
        record["source"]["head_sha"] = "d" * 40
        record["source"]["base_sha"] = "b" * 40
        record["run"]["event"] = "pull_request"
        record["run"]["ref"] = "refs/pull/7/merge"
        run = FakeGitHub().run | {"pull_requests": [{"number": 7}]}
        with self.assertRaisesRegex(VerificationError, "source.head_sha"):
            verify_record(record, FakeGitHub(run=run))

    def test_pull_request_wrong_ref_fails(self):
        record = fixture()
        record["source"]["head_sha"] = "c" * 40
        record["source"]["base_sha"] = "b" * 40
        record["run"]["event"] = "pull_request"
        record["run"]["ref"] = "refs/pull/8/merge"
        run = FakeGitHub().run | {"head_sha": "c" * 40, "pull_requests": [{"number": 7}]}
        with self.assertRaisesRegex(VerificationError, "synthetic merge ref"):
            verify_record(record, FakeGitHub(run=run))

    def test_synthetic_merge_with_wrong_parents_fails(self):
        record = fixture()
        record["source"]["head_sha"] = "c" * 40
        record["source"]["base_sha"] = "b" * 40
        record["source"]["merge_commit_sha"] = "a" * 40
        record["run"]["event"] = "pull_request"
        record["run"]["ref"] = "refs/pull/7/merge"
        run = FakeGitHub().run | {"head_sha": "c" * 40, "pull_requests": [{"number": 7}]}
        commit = {"sha": "a" * 40, "commit": {"tree": {"sha": "b" * 40}},
                  "parents": [{"sha": "e" * 40}, {"sha": "c" * 40}]}
        fake = FakeGitHub(run=run, commit=commit)
        with self.assertRaisesRegex(VerificationError, "parents do not match"):
            verify_record(record, fake)


if __name__ == "__main__":
    unittest.main()
