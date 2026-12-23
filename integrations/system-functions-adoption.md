# System Functions catalogue adoption

**Consumer:** Agentic-Operation/agent-bootstrap-management  
**Source:** technehub-labs/dea-catalog-system-functions  
**Adoption state:** staged; reference-resolution audit is report-only pending source/consumer remediation.

## Approved source pin

The consumer-owned pin manifest is `integrations/catalog-reference-pins.yaml`. It records:

- the owner-confirmed catalogue revision `v1-alpha/index-1.3`;
- the exact commit SHA used for both the pinned and current views;
- the owner-confirmation evidence from catalogue issue #25;
- the authoritative declaration adapter: root `entities/v1-alpha/index.yaml` → `domains[].index` → each domain index's `functions[]`;
- the lifecycle policy confirmed by the Information System Function domain owner.

The inline `catalog_ref.pinned_version` remains `1.3`, matching the catalogue root index's declared version. The release label `v1-alpha/index-1.3` is recorded separately to avoid conflating the release label with the index's version field.

## Lifecycle boundary

All System Function references in the worked bootstrap currently use `planned`. That permits planning/design-time modelling only. It does not establish implementation, deployment, runtime availability, or production referenceability.

Spec-444 therefore requires `system_function_reference_mode: planning_design_time` for the current specimen and prohibits deployment inventory while planned System Function references remain. Production mode accepts only `active` targets.

## Root-index audit findings

The root index enumerates 15 domain indexes containing **641** function entries. The pinned repository contains **644** physical `function.yaml` records; three records are not in the owner-declared root-index population and are not referenceable through this pin.

The Loyalty Management Agent bootstrap has seven System Function references. The current pinned root-index surface resolves only one of them; six produce XREF-001 dangling-reference findings. The audit workflow retains the full JSON report as an artifact and is temporarily report-only so the adoption PR can land without disguising or silently replacing those references.

These findings require explicit remediation before the reference audit becomes a blocking CI gate:

1. Resolve the six missing IDs through owner-approved catalogue admission or correct the consuming references through a reviewed semantic mapping.
2. Reconcile the three physical-but-unindexed function records with the catalogue owner; do not expand the declaration surface by scanning directories.
3. After the source and consumer changes are merged, remove report-only mode and make the snapshot audit a required gate.

## Temporal and runtime semantics

The pin is immutable evidence of what the consumer referenced. A later upstream revision triggers re-validation of continued use; it does not rewrite the consumer artifact's historical identity. The reference is embedded in the consumer artifact, is resolved as-of-pin during validation, and is never resolved by a deployed runtime.
