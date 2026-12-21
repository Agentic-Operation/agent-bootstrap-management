# Migration note — Spec-444 provenance and I-0 re-base (AO-ATP-004)

**Provenance (historical, non-normative):** Spec-444 descends from the TMF444 v1.0.0 alpha
(AI Agent Bootstrap Specification). That lineage is recorded here for traceability only; since the
AO-ATP-004 I-0 re-base (owner decision 2026-12-21) no normative reference to it — or to any other
TMF asset (GB1033, OASF-prefixed ids, eTOM, SID, IG1412, TMF Open APIs, ODA, ODP-EL) — remains in
this repository's normative content.

**What changed in the re-base** (governing document: `AO-ATP-004-I0-rebase-mapping.md` v0.2.0,
status *Decided*, in `Agentic-Operation/agent-conformance`):

- `skill_bindings[].skill_id` is an OpenDEA entity id (`dea:information-system-function-*` &c.)
  carrying a `catalog_ref` block; the former `source_taxonomy` field and legacy-prefixed ids are
  retired (new entities go through the owning catalog's CR process).
- `skill_bindings[].bound_core_task` references `dea-catalog-business-processes` (`processes:*` ids).
- `tool_bindings` keys are integration interface refs (IFI/ISS ids + `catalog_ref`) joining the
  profile §5.2 `integration_interface_ref` (cross-check C9).
- Extension URIs use the ratified namespace `https://github.com/Agentic-Operation/.github/extensions/`
  (OP-1). Spec names and `SPEC44X_SCHEMAS` env vars are unchanged (OP-2).
- The former `delta-vs-TMF444.md` annex is retired into this note; extensions **[EXT]** remain
  marked in `SPEC-444.md` (§2.2 `model_bindings`, §6.2 `environments[]`, §6.3 inventory record,
  §8 per-environment `pre_deploy`, `model-authority-record.schema.json`) and are tracked against
  the mapping rows instead.

**Cross-checks:** C1–C20 (triad joins) plus C21–C24 (catalog-reference resolution, lifecycle and
pin checks) — see `annexes/cross-check-manifest.md`; enforced by `conformance-kit/validators/`
and the I-1 gate `check_cross_catalog_refs.py`.
