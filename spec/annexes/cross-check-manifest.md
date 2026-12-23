# Cross-check manifest — Spec-444 side

The full triad manifest (C1–C24) is canonical in
`agent-profile-management/spec/annexes/cross-check-manifest.md`. Bootstrap-side joins enforced by
`conformance-kit/validators/bootstrap_validate.py` + `crosscheck.py` (C1–C20), with catalog-reference
resolution, lifecycle and pin checks (C21–C24) enforced by the I-1 gate
`validators/check_cross_catalog_refs.py` (rules XREF-001..005). Identifier shapes and `catalog_ref`
blocks are defined in `conformance-kit/validators/opendea_refs.py` (AO-ATP-004 I-0/I-2).

- C1–C6 identity/CID/integrity: bootstrap Front Matter ≡ profile ≡ card.
- C7/C8: `skill_bindings[*].skill_id` ⊇ profile §4.2 skill ids (OpenDEA entity ids + `catalog_ref`,
  string equality); `bound_core_task` (`processes:*` id) matches profile §4.1 per skill.
- C9: `tool_bindings` keys are IFI/ISS ids (+ `catalog_ref`) joining profile §5.2
  `integration_interface_ref`.
- C10: `protocol_handlers` keys ⊇ profile §6.1 protocol.
- C13: `security_config.auth.provider` consistent with profile §8.3.
- C16: `testing.acceptance_criteria` metric names + thresholds match profile §9.
- C17: `lifecycle_hooks.post_bootstrap` emits the autonomy case at L3+.
- C19 [EXT]: `model_bindings` ≡ profile §3.1/§9.2 model refs ≡ card `modelGovernance`.
- C20 [EXT]: `environments[*].name` ≡ profile §10.1a ≡ card `environment-instances`; `inventory[].environment` ∈ `environments[*].name`.
- C6 [EXT]: `inventory[].artifact_cid` must match the Sigstore-signed artifact in the transparency log (stage-3 runtime check).
- C21–C24: every OpenDEA reference in the bootstrap (skill ids, bound core tasks, tool-binding
  interface refs, `catalog_ref` blocks) resolves in the pinned catalog clone set, with no
  retired/deprecated targets, no planned/candidate targets in production-bound artifacts
  (`--strict`), and no version-pin drift (`--expect-version`).
- C25: for every shared skill id, the complete `catalog_ref` block (catalog, pinned version,
  entity id, lifecycle status, role) is identical across Spec-443, Spec-444 and Spec-445.
