#!/usr/bin/env python3
"""Validate Spec-444 OpenDEA references against an immutable consumer-owned catalog pin.

The validator is offline: the workflow supplies a checkout of the pinned catalog.
The root index is the authority for which domain indexes form the declared surface.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath

import yaml


def safe_path(root: Path, base: Path, value: str) -> Path:
    rel = PurePosixPath(value)
    if rel.is_absolute() or ".." in rel.parts:
        raise ValueError(f"catalog declaration path escapes snapshot: {value}")
    resolved = (base / Path(*rel.parts)).resolve()
    if not resolved.is_relative_to(root.resolve()):
        raise ValueError(f"catalog declaration path escapes snapshot: {value}")
    return resolved


def nested_value(doc, dotted: str):
    value = doc
    for part in dotted.split("."):
        if not isinstance(value, dict) or part not in value:
            return None
        value = value[part]
    return value


def load_declared_functions(snapshot: Path, spec: dict, errors: list[str]):
    declaration = spec["declaration"]
    root_index_path = safe_path(snapshot, snapshot, declaration["paths_from_index"])
    if not root_index_path.is_file():
        raise ValueError(f"root index not found: {declaration['paths_from_index']}")
    root_doc = yaml.safe_load(root_index_path.read_text(encoding="utf-8")) or {}
    if root_doc.get("catalog") != spec["catalog_id"]:
        errors.append(
            f"root index catalog identity {root_doc.get('catalog')!r} does not match "
            f"manifest {spec['catalog_id']!r}"
        )
    if str(root_doc.get("version")) != str(spec["pinned_version"]):
        errors.append(
            f"root index version {root_doc.get('version')!r} does not match "
            f"pinned_version {spec['pinned_version']!r}"
        )

    entries = nested_value(root_doc, declaration.get("index_entries_path", "domains"))
    if not isinstance(entries, list) or not entries:
        raise ValueError("root index does not contain a non-empty declared domain-index list")

    indexed: dict[str, dict] = {}
    used_paths: set[Path] = set()
    for entry in entries:
        field = declaration.get("index_file_field", "index")
        if not isinstance(entry, dict) or not isinstance(entry.get(field), str):
            raise ValueError(f"root index entry must contain a string {field!r} path")
        domain_path = safe_path(snapshot, root_index_path.parent, entry[field])
        if domain_path in used_paths:
            raise ValueError(f"duplicate domain index path: {entry[field]}")
        used_paths.add(domain_path)
        if not domain_path.is_file():
            raise ValueError(f"declared domain index not found: {entry[field]}")
        domain_doc = yaml.safe_load(domain_path.read_text(encoding="utf-8")) or {}
        rows = nested_value(domain_doc, declaration.get("entities_path", "functions"))
        if not isinstance(rows, list):
            raise ValueError(f"{entry[field]} does not contain a functions list")
        expected_count = entry.get("function_count")
        if expected_count is not None and expected_count != len(rows):
            errors.append(
                f"{entry[field]} function_count={expected_count} but index contains {len(rows)} rows"
            )
        for row in rows:
            if not isinstance(row, dict):
                raise ValueError(f"{entry[field]} contains a non-object function row")
            entity_id = row.get(declaration.get("id_field", "id"))
            lifecycle = row.get(declaration.get("lifecycle_field", "lifecycle_status"))
            if not isinstance(entity_id, str) or not entity_id:
                raise ValueError(f"{entry[field]} contains a function without an id")
            if entity_id in indexed:
                raise ValueError(f"duplicate function id in declared indexes: {entity_id}")
            indexed[entity_id] = {"lifecycle_status": lifecycle, "index_file": entry[field]}

    physical_ids: set[str] = set()
    physical_files = sorted(snapshot.glob("entities/v1-alpha/domains/**/function.yaml"))
    for path in physical_files:
        record = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        entity_id = record.get("id") if isinstance(record, dict) else None
        if entity_id:
            physical_ids.add(entity_id)
    unindexed = sorted(physical_ids - set(indexed))
    if unindexed:
        errors.append(f"{len(unindexed)} physical function record(s) are outside the root-index declaration and are not referenceable through this pin: " + ", ".join(unindexed))
    if len(physical_files) != len(indexed):
        errors.append(f"physical function record count {len(physical_files)} does not match declared indexed function count {len(indexed)}")
    return indexed, len(physical_files), unindexed, len(entries)


def validate(manifest: dict, artifact: dict, snapshot: Path, snapshot_commit: str):
    errors: list[str] = []
    warnings: list[str] = []
    consumer = manifest.get("consumer", {}).get("repository")
    catalog_name = "dea-catalog-system-functions"
    spec = manifest.get("catalogs", {}).get(catalog_name)
    if not isinstance(spec, dict):
        raise ValueError(f"manifest has no {catalog_name} entry")
    if snapshot_commit != spec.get("pinned_commit"):
        errors.append(
            f"snapshot commit {snapshot_commit!r} does not match pinned_commit "
            f"{spec.get('pinned_commit')!r}"
        )
    if spec.get("pinned_commit") != spec.get("current_commit"):
        warnings.append("pinned and current commits differ; revalidation is required")
    if spec.get("pinned_version") != spec.get("current_version"):
        warnings.append("pinned and current versions differ; revalidation is required")
    if not spec.get("owner_confirmation", {}).get("evidence_url"):
        errors.append("consumer pin manifest lacks owner-confirmation evidence")

    indexed, physical_count, unindexed, domain_count = load_declared_functions(snapshot, spec, errors)
    if unindexed:
        warnings.append(
            f"{len(unindexed)} physical function record(s) are outside the root-index declaration "
            "and are not referenceable through this pin"
        )

    bp = artifact.get("bootstrap_profile", {})
    mode = bp.get("system_function_reference_mode")
    if mode not in ("planning_design_time", "production"):
        errors.append(
            "bootstrap_profile.system_function_reference_mode must be "
            "planning_design_time or production"
        )

    refs = []
    for binding in bp.get("skill_bindings", []):
        ref = binding.get("catalog_ref", {})
        if isinstance(ref, dict) and ref.get("catalog") == catalog_name:
            refs.append((binding, ref))

    resolved = 0
    planned_count = 0
    for binding, ref in refs:
        entity_id = ref.get("entity_id")
        if entity_id != binding.get("skill_id"):
            errors.append(
                f"{binding.get('skill_id')}: catalog_ref.entity_id does not equal skill_id"
            )
        if str(ref.get("pinned_version")) != str(spec.get("pinned_version")):
            errors.append(
                f"{entity_id}: pinned_version {ref.get('pinned_version')!r} does not match "
                f"consumer manifest {spec.get('pinned_version')!r}"
            )
        target = indexed.get(entity_id)
        if target is None:
            errors.append(
                f"XREF-001: {entity_id!r} is not present in the owner-declared root-index surface"
            )
            continue
        resolved += 1
        actual_lifecycle = target.get("lifecycle_status")
        declared_lifecycle = ref.get("lifecycle_status")
        if declared_lifecycle != actual_lifecycle:
            errors.append(
                f"{entity_id}: catalog_ref.lifecycle_status {declared_lifecycle!r} "
                f"does not match pinned catalog state {actual_lifecycle!r}"
            )
        if actual_lifecycle == "planned":
            planned_count += 1
            if mode == "production":
                errors.append(
                    f"{entity_id}: planned System Function is not referenceable in production mode"
                )
        elif actual_lifecycle != "active":
            errors.append(
                f"{entity_id}: lifecycle {actual_lifecycle!r} is not permitted for current-use references"
            )

    inventory = bp.get("inventory") or []
    if planned_count and inventory:
        errors.append(
            "planned System Function references are planning/design-time only; "
            "deployment inventory must be empty"
        )
    if mode == "planning_design_time" and inventory:
        errors.append(
            "planning_design_time mode must not claim deployed instances in inventory"
        )

    report = {
        "consumer": consumer,
        "artifact": manifest.get("consumer", {}).get("artifacts", []),
        "catalog": catalog_name,
        "catalog_id": spec.get("catalog_id"),
        "pinned_version": spec.get("pinned_version"),
        "pinned_commit": spec.get("pinned_commit"),
        "snapshot_commit": snapshot_commit,
        "declared_domain_index_count": domain_count,
        "indexed_function_count": len(indexed),
        "physical_function_record_count": physical_count,
        "unindexed_function_ids": unindexed,
        "references_checked": len(refs),
        "references_resolved": resolved,
        "planned_reference_count": planned_count,
        "errors": errors,
        "warnings": warnings,
        "ok": not errors,
    }
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--artifact", required=True)
    parser.add_argument("--snapshot", required=True)
    parser.add_argument("--snapshot-commit", required=True)
    parser.add_argument("--report")
    parser.add_argument("--report-only", action="store_true",
                        help="emit findings without failing CI during staged adoption")
    args = parser.parse_args(argv)

    manifest = yaml.safe_load(Path(args.manifest).read_text(encoding="utf-8"))
    artifact = yaml.safe_load(Path(args.artifact).read_text(encoding="utf-8"))
    report = validate(manifest, artifact, Path(args.snapshot), args.snapshot_commit)
    output = json.dumps(report, indent=2)
    if args.report:
        Path(args.report).write_text(output + "\n", encoding="utf-8")
    print(output)
    return 0 if report["ok"] or args.report_only else 1


if __name__ == "__main__":
    raise SystemExit(main())
