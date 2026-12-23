import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "conformance-kit/validators"))

from catalog_reference_pins import validate
import yaml


def fixture(tmp_path):
    snapshot = tmp_path / "snapshot"
    domain = snapshot / "entities/v1-alpha/domains/identity"
    domain.mkdir(parents=True)
    (snapshot / "entities/v1-alpha/index.yaml").write_text(yaml.safe_dump({
        "catalog": "dea-catalog-information-system-functions",
        "version": "1.3",
        "domains": [{"index": "domains/identity/index.yaml", "function_count": 2}],
    }))
    (domain / "index.yaml").write_text(yaml.safe_dump({
        "functions": [
            {"id": "dea:information-system-function-identity-registration",
             "lifecycle_status": "planned"},
            {"id": "dea:information-system-function-authentication",
             "lifecycle_status": "active"},
        ],
    }))
    for slug, entity_id, lifecycle in (
        ("registration", "dea:information-system-function-identity-registration", "planned"),
        ("authentication", "dea:information-system-function-authentication", "active"),
        ("orphan", "dea:information-system-function-unindexed", "planned"),
    ):
        record_dir = domain / "functions" / f"dea-isf-{slug}"
        record_dir.mkdir(parents=True)
        (record_dir / "function.yaml").write_text(yaml.safe_dump({
            "id": entity_id, "lifecycle_status": lifecycle,
        }))

    manifest = {
        "consumer": {
            "repository": "Agentic-Operation/agent-bootstrap-management",
            "artifacts": ["examples/loyalty-agent/bootstrap.yaml"],
        },
        "catalogs": {
            "dea-catalog-system-functions": {
                "catalog_id": "dea-catalog-information-system-functions",
                "pinned_version": "1.3",
                "current_version": "1.3",
                "pinned_commit": "abc123",
                "current_commit": "abc123",
                "owner_confirmation": {"evidence_url": "https://example.invalid/evidence"},
                "declaration": {
                    "paths_from_index": "entities/v1-alpha/index.yaml",
                    "index_entries_path": "domains",
                    "index_file_field": "index",
                    "entities_path": "functions",
                    "id_field": "id",
                    "lifecycle_field": "lifecycle_status",
                },
            },
        },
    }
    artifact = {
        "bootstrap_profile": {
            "system_function_reference_mode": "planning_design_time",
            "skill_bindings": [{
                "skill_id": "dea:information-system-function-identity-registration",
                "catalog_ref": {
                    "catalog": "dea-catalog-system-functions",
                    "pinned_version": "1.3",
                    "entity_id": "dea:information-system-function-identity-registration",
                    "lifecycle_status": "planned",
                    "role": "skill",
                },
            }],
            "inventory": [],
        },
    }
    return manifest, artifact, snapshot


def test_unindexed_physical_record_fails_blocking_audit(tmp_path):
    manifest, artifact, snapshot = fixture(tmp_path)
    report = validate(manifest, artifact, snapshot, "abc123")
    assert report["ok"] is False
    assert report["indexed_function_count"] == 2
    assert report["physical_function_record_count"] == 3
    assert report["unindexed_function_ids"] == [
        "dea:information-system-function-unindexed"
    ]
    assert any("outside the root-index declaration" in error for error in report["errors"])
    assert report["references_resolved"] == 1
    assert report["planned_reference_count"] == 1


def test_fully_reconciled_snapshot_passes(tmp_path):
    manifest, artifact, snapshot = fixture(tmp_path)
    orphan = snapshot / "entities/v1-alpha/domains/identity/functions/dea-isf-orphan/function.yaml"
    orphan.unlink()
    orphan.parent.rmdir()
    report = validate(manifest, artifact, snapshot, "abc123")
    assert report["ok"] is True
    assert report["indexed_function_count"] == 2
    assert report["physical_function_record_count"] == 2
    assert report["unindexed_function_ids"] == []


def test_missing_reference_is_dangling(tmp_path):
    manifest, artifact, snapshot = fixture(tmp_path)
    artifact["bootstrap_profile"]["skill_bindings"][0]["skill_id"] = "dea:information-system-function-missing"
    artifact["bootstrap_profile"]["skill_bindings"][0]["catalog_ref"]["entity_id"] = "dea:information-system-function-missing"
    report = validate(manifest, artifact, snapshot, "abc123")
    assert report["ok"] is False
    assert any("XREF-001" in error for error in report["errors"])


def test_planned_reference_cannot_be_production_or_deployed(tmp_path):
    manifest, artifact, snapshot = fixture(tmp_path)
    bp = artifact["bootstrap_profile"]
    bp["system_function_reference_mode"] = "production"
    report = validate(manifest, artifact, snapshot, "abc123")
    assert any("not referenceable in production mode" in error for error in report["errors"])
    bp["system_function_reference_mode"] = "planning_design_time"
    bp["inventory"] = [{"environment": "dev", "rollout": {"state": "active"}}]
    report = validate(manifest, artifact, snapshot, "abc123")
    assert any("inventory must be empty" in error for error in report["errors"])


def test_snapshot_commit_must_match_manifest_pin(tmp_path):
    manifest, artifact, snapshot = fixture(tmp_path)
    report = validate(manifest, artifact, snapshot, "different")
    assert any("does not match pinned_commit" in error for error in report["errors"])


def test_root_index_path_traversal_is_rejected(tmp_path):
    manifest, artifact, snapshot = fixture(tmp_path)
    manifest["catalogs"]["dea-catalog-system-functions"]["declaration"]["paths_from_index"] = "../outside/index.yaml"
    try:
        validate(manifest, artifact, snapshot, "abc123")
    except ValueError as exc:
        assert "escapes snapshot" in str(exc)
    else:
        raise AssertionError("root-index path traversal was accepted")
