# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions follow SemVer.

## [Unreleased]

### Added (CR-024 consumer adoption)

- Consumer-owned System Functions pin manifest and offline root-index validator; Spec-444 now distinguishes planning/design-time references from production references and rejects deployed inventory while System Function targets remain planned. The current source audit records six unresolved example IDs for follow-up rather than inventing references; the executable audit confirms all 644 physical function records are in the root-index population.

### Changed

- **AO-ATP-004 I-0 re-base** (owner decision 2026-12-21; governing mapping `AO-ATP-004-I0-rebase-mapping.md` v0.2.0 *Decided*): spec text, JSON schema, worked example, conformance-kit validators and docs now reference **OpenDEA entity ids with `catalog_ref` blocks only**. Highlights: `skill_bindings[].skill_id` as `dea:information-system-function-*` ids + `catalog_ref` (the `source_taxonomy` field is retired), `bound_core_task` as BP `processes:*` refs, `tool_bindings` keys as IFI/ISS `integration-interface` refs + `catalog_ref` (C9), ratified extension namespace `https://github.com/Agentic-Operation/.github/extensions/` (OP-1). The `delta-vs-TMF444.md` annex is retired into `spec/annexes/MIGRATION-NOTE.md`; the cross-check manifest is extended to C1–C24 (catalog-reference joins enforced by the I-1 gate). Conformance-kit validators replaced with the canonical re-based versions from agent-conformance (+ `opendea_refs.py`). **OP-6:** core-task → BP process assignments in the worked example mirror the Spec-443 profile PR and are proposals for owner confirmation.

### Added

- Trust-model alignment: README section mapping Spec-444 (Identity & Provenance, Capability & Policy) to the Agentic Operations Trust Model (CR-AO-ORG-003).
- Phase 0 communication package: triad overview, audience one-pagers, model management authority
  overview, glossary, FAQ, conformance cheat sheet, worked-example walkthrough, references index,
  architecture diagrams (mermaid).
- Repo scaffolding: `docs/`, `spec/`, `schemas/`, `examples/`, `conformance-kit/`, `api/`, `tools/`,
  `integrations/`, `user-tools/`, `tests/`, GitHub templates and docs-lint workflow, pre-commit config.

### Added (Phase 1)

- `spec/SPEC-444.md` normative draft v1.0.0-alpha with extensions: §2.2 `model_bindings`, §6.2
  `environments[]` overrides, §6.3 per-environment deployment/inventory record, §8 per-env pre_deploy;
  annexes incl. `model-authority-record.schema.json`.
- `schemas/`: bootstrap, environment-override, inventory-record JSON Schemas.
- Worked example: `examples/loyalty-agent/bootstrap.yaml` + `environments/prod.yaml`.
- `conformance-kit/`: `bootstrap_validate.py`, `crosscheck.py`, pytest suite, CI gate; active
  `.github/workflows/ci-gate.yml`.
- `api/openapi/bootstrap-api.yaml` (validate / scaffold / deploy / inventory / rollback).

### Added (Phase 2)

- `integrations/model-authority/model_authority.py`: reference Model Management Authority implementing
  `spec/annexes/model-authority-record.schema.json` — register/resolve (pinned id+version+CID)/deprecate
  with re-certification webhooks (C19).
- `tools/cli/spec444.py`: validate / scaffold / deploy (env override merge + model resolution + hooks +
  inventory + registry env-instance update) / inventory / rollback.
- CI: ci-gate runs validate + scaffold smoke; new `cross-triad` job runs crosscheck.py across siblings.

### Changed (Phase 2 reshape)

- `integrations/model-authority/` moved to **model-authority** repo (schema annex stays canonical in
  `spec/annexes/model-authority-record.schema.json`); `spec444 deploy/inventory` delegate to
  **agent-rollout-controller** service.
- Comms pack moved to **agent-standard-docs**; `docs/communication/` is now a pointer.
- `cross-triad` CI job uses **agent-conformance** validators; README/REFERENCES link all service repos.
