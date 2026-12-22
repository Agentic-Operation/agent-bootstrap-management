# References — related sources and authority precedence

Canonical copy: `agent-profile-management`. Mirrored in `agent-bootstrap-management` and
`agent-discovery-card`. Re-based per AO-ATP-004 I-0 (2026-12-21): OpenDEA catalogs are the
normative semantic reference; TMF lineage is provenance only (see `spec/annexes/MIGRATION-NOTE.md`).

## OpenDEA (normative semantic reference)

Every reference carries a `catalog_ref` block `{catalog, pinned_version, entity_id, lifecycle_status,
role}` (AO-ATP-004 I-2); resolution and lifecycle are enforced by the I-1 gate
(`check_cross_catalog_refs.py`, rules XREF-001..005).

| Source | Used for | Authority note |
|---|---|---|
| [aocl](https://github.com/technehub-labs/aocl) | L1–L5 autonomy maturity, vectors, HITL/HOTL/HOOTL interaction model (`autonomy_assessment`) | **Authoritative** for autonomy assessment (OP-3) |
| [dea-catalog-business-processes](https://github.com/technehub-labs/dea-catalog-business-processes) | Core tasks, `bound_core_task` (`processes:*` ids) | Authoritative for business processes |
| [dea-catalog-system-functions](https://github.com/technehub-labs/dea-catalog-system-functions) | Skill/function ids (`dea:information-system-function-*`), F2–F4 decomposition | Authoritative for granular functions |
| [dea-catalog-business-capabilities](https://github.com/technehub-labs/dea-catalog-business-capabilities) | `bound_business_capability` (`capabilities:capability-*`) | Authoritative for business capabilities |
| [dea-catalog-integration-interfaces](https://github.com/technehub-labs/dea-catalog-integration-interfaces) + [dea-catalog-information-system-services](https://github.com/technehub-labs/dea-catalog-information-system-services) | `tool_bindings` keys / `integration_interface_ref` (IFI/ISS ids) | Authoritative for interaction boundaries / services |
| [dea-catalog-information-models](https://github.com/technehub-labs/dea-catalog-information-models) + [dea-catalog-information-assets](https://github.com/technehub-labs/dea-catalog-information-assets) | Data contracts (`format: opendea-information-model`), data entities | Authoritative for information structure / consumable forms |
| [dea-catalog-data-products](https://github.com/technehub-labs/dea-catalog-data-products) | Critical data inputs, source systems of record, quality SLAs | Authoritative for data products (SLA-backed) |
| [dea-catalog-application-components](https://github.com/technehub-labs/dea-catalog-application-components) | `component_relationship`, `executing_component_refs` (ISC/APC ids) | Authoritative for deployable components |
| [dea-catalog-guardrails](https://github.com/technehub-labs/dea-catalog-guardrails) | Deontic embargoes/burdens (`dea:guardrail-*`) with enforcement maturity | Authoritative for enforceable constraints |
| [dea-catalog-metrics](https://github.com/technehub-labs/dea-catalog-metrics) | §9 metric definitions (`dea:metric-*`) | Authoritative for performance metrics |
| [dea-catalog-actors](https://github.com/technehub-labs/dea-catalog-actors) | Performers incl. AI agents (identity join with agent-registry, D1) | Authoritative for actors |
| [dea-catalog-agent-foundry](https://github.com/technehub-labs/dea-catalog-agent-foundry) | Agent patterns, platform specs, orchestration; extension namespace host (OP-1: extensions are hosted under `Agentic-Operation/.github`) | Authoritative for agent patterns |
| [dea-metamodel](https://github.com/technehub-labs/dea-metamodel) · [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework) · [dea-governance](https://github.com/technehub-labs/dea-governance) | Entity semantics, layer allocations, identity/lifecycle/conformance standards (CR-012) | Authoritative for the entity system |

## Provenance (historical, non-normative)

| Source | Used for | Authority note |
|---|---|---|
| TMF443 / TMF444 / TMF445 v1.0.0 alphas | Historical lineage of Spec-443 / Spec-444 / Spec-445 | Non-normative since AO-ATP-004 I-0 (2026-12-21); see `spec/annexes/MIGRATION-NOTE.md` |
| IG1412, GB921 eTOM, GB922 SID, GB988, GB1022, GB1033, TMF Open APIs, ODP-EL, ODA | Conventional names of the original assets | Entry-point labels only — see `README_ODA_application.md` in agent-standard-docs for the conventional→OpenDEA mapping guide; no normative references remain |

## External standards (retained — non-TMF)

| Source | Used for | Authority note |
|---|---|---|
| A2A Protocol (Agent Card v1.0, JSON-RPC 2.0) | Base of Spec-445 card; handshake | **Authoritative** for A2A base fields; every A2A card is a valid Spec-445 card |
| IETF Web of Agents / HAIDIP draft | `/.well-known/woa.json` discovery, envelope | IETF |
| Model Context Protocol (MCP) | Tools/resources, `mcp_servers` config | MCP spec |
| Sigstore / Rekor | `integrity_wrapper`, signing lifecycle hooks | CNCF |
| NIST AI RMF (adversarial ML, AAI001–006, AI 100-1/100-3) | Risk mapping (§8.2) | NIST |
| JSON Schema draft-07 / OpenAPI 3.x | Normative schemas in `schemas/`, APIs in `api/openapi/` | IETF / OAI |

## Precedence rule (from the triad, re-based)

Where documents differ: **aocl** for autonomy maturity; the **OpenDEA cardinal catalogs** for
referenced business/system semantics; **A2A** for base card fields; the owning **Spec-44X** for its
extensions. TMF lineage is provenance only.

## Runtime services (this org)

| Service | Repo |
|---|---|
| Agent Card Registry | [Agent-Registry](https://github.com/Agentic-Operation/Agent-Registry) |
| Model Management Authority (this repo's schema annex) | [model-authority](https://github.com/Agentic-Operation/model-authority) |
| Rollout controller (this repo's bootstrap API deploy/inventory/rollback) | [agent-rollout-controller](https://github.com/Agentic-Operation/agent-rollout-controller) |
| Orchestrator (swarm/hierarchy) | [agent-orchestrator](https://github.com/Agentic-Operation/agent-orchestrator) |
| Tool & MCP manager (this repo's §3) | [tool-mcp-manager](https://github.com/Agentic-Operation/tool-mcp-manager) |
| Conformance kit | [agent-conformance](https://github.com/Agentic-Operation/agent-conformance) |
| Published docs / comms pack (canonical) | [agent-standard-docs](https://github.com/Agentic-Operation/agent-standard-docs) |
| ODA application how-to (conventional names → OpenDEA) | [README_ODA_application.md](https://github.com/Agentic-Operation/agent-standard-docs/blob/main/README_ODA_application.md) |
