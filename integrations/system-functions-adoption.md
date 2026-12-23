# System Functions catalogue adoption

**Consumer:** Agentic-Operation/agent-bootstrap-management  
**Source:** technehub-labs/dea-catalog-system-functions  
**Adoption state:** source references resolved at the pinned snapshot; audit remains report-only pending coordinated Spec-443/444/445 alignment.

## Approved source pin

The consumer-owned pin manifest is `integrations/catalog-reference-pins.yaml`. It records:

- the owner-approved catalogue revision `v1-alpha/index-1.4`;
- the exact immutable commit SHA `bdd504363a768e688c8deb17ddcf3814bba0a7cd` used for both the pinned and current views;
- the owner-confirmation evidence from catalogue issue #25;
- the authoritative declaration adapter: root `entities/v1-alpha/index.yaml` → `domains[].index` → each domain index's `functions[]`;
- the lifecycle policy confirmed by the Information System Function domain owner.

The inline `catalog_ref.pinned_version` is `1.4`, matching the catalogue root index's declared version. The release label `v1-alpha/index-1.4` is recorded separately to avoid conflating the release label with the index's version field. The exact commit is the immutable source snapshot; later catalogue changes do not mutate this pin.

## Lifecycle boundary

All System Function references in the worked bootstrap currently use `planned`. That permits planning/design-time modelling only. It does not establish implementation, deployment, runtime availability, or production referenceability.

Spec-444 therefore requires `system_function_reference_mode: planning_design_time` for the current specimen and prohibits deployment inventory while planned System Function references remain. Production mode accepts only `active` targets.

## Root-index audit findings

The root index enumerates 15 domain indexes containing **650** function entries. The pinned repository contains **650** physical `function.yaml` records; the consumer audit must confirm that the physical records and owner-declared index population reconcile at this revision, with no unindexed function records.

The Loyalty Management Agent bootstrap has seven System Function references. The six previously unresolved identifiers have now been admitted by the catalogue owner and are present in the v1.4 root-index declaration surface alongside the previously resolving reference. All seven inline System Function catalog_ref entries in the worked bootstrap now declare pinned_version 1.4, matching the consumer pin manifest. The report-only audit verifies all seven resolutions against the pinned commit and records findings without gating CI. The audit workflow retains the full JSON report as an artifact and remains report-only while the coordinated Spec-443/444/445 adoption is completed.

The source-side identifier remediation is complete through owner-approved catalogue admission. The remaining adoption gates are:

1. Verify that the refreshed consumer audit resolves all seven references through the declared root-index surface, without directory scanning or fallback substitution.
2. Complete coordinated Spec-443 / Spec-444 / Spec-445 alignment, including removal of unsupported deployment-instance claims from the Spec-445 worked card.
3. Only after that coordinated review, convert the report-only audit to a blocking required gate.

## Temporal and runtime semantics

The pin is immutable evidence of what the consumer referenced. A later upstream revision triggers re-validation of continued use; it does not rewrite the consumer artifact's historical identity. The reference is embedded in the consumer artifact, is resolved as-of-pin during validation, and is never resolved by a deployed runtime.


## P6 source admission evidence

The six loyalty function identifiers were admitted by catalogue-owner disposition recorded in [CR-IS-CAT-01C-P6](https://github.com/technehub-labs/dea-catalog-system-functions/blob/bdd504363a768e688c8deb17ddcf3814bba0a7cd/change-requests/CR-IS-CAT-01C-P6-agentic-loyalty-function-admission.md) and implemented in [catalogue PR #29](https://github.com/technehub-labs/dea-catalog-system-functions/pull/29). The source records remain `planned`; this does not establish production implementation or referenceability.
