# AI Agent Bootstrap Management: Spec-444

## An AI Agent Bootstrap Specification

**Spec-444** is the *onboard* contract of the agent triad: a declarative YAML (`bootstrap_profile` root
key) that, when processed by a runtime scaffolder, instantiates an AI agent as a runnable component —
runtime targeting, skill bindings to code/models, **tool & MCP server bindings**, protocol handlers,
security/secrets injection, deployment & observability, validation, and lifecycle hooks.

Spec-444 extensions (marked **[EXT]**, tracked against the AO-ATP-004 I-0 mapping rows):
per-environment `environments[]` overrides, `model_bindings` resolved through the Model Management
Authority, and the **per-environment deployment/inventory record** (which agent version is live where).

- **Status:** Draft — `spec/SPEC-444.md` v1.0.0-alpha merged on `main` (PRs #1–#3), re-based per
  AO-ATP-004 I-0 (2026-12-21): OpenDEA references only. Comms pack canonical in [agent-standard-docs](https://github.com/Agentic-Operation/agent-standard-docs);
  provenance note in `spec/annexes/MIGRATION-NOTE.md`. **License:** Apache-2.0

Canonical concept: [AI Agent](https://github.com/Enterprise-Semantics/ai-agent),
identifier `ES:CONCEPT:ai-agent`. The definition describes the agent entity;
this specification defines its artifact. AI involvement does not by itself
imply agentic behavior, autonomy, authorization, or permission to act.

Runtime autonomy enforcement MUST implement the versioned mandate referenced by Spec-443 and MUST NOT increase its decision or action authority. The governing levels are defined in the [AI Agent Autonomy Model](https://github.com/Enterprise-Semantics/ai-agent/blob/main/docs/autonomy-model.md); AOCL maturity is separate.

## The triad (sibling repos)

| Verb | Spec | Repo |
|---|---|---|
| Define | Spec-443 | [`agent-profile-management`](https://github.com/Agentic-Operation/agent-profile-management) |
| **Onboard** (this repo) | Spec-444 | `Agentic-Operation/agent-bootstrap-management` |
| Source | Spec-445 | [`agent-discovery-card`](https://github.com/Agentic-Operation/agent-discovery-card) |

Join keys across the triad: identity fields (`id`, `uuid`, `version`, `provider`, CID, `integrity_wrapper`),
skill ids (OpenDEA entity ids + `catalog_ref` blocks), and bidirectional companion pointers. System
Function references are pinned to the owner-confirmed root-index surface; `planned` entries are
planning/design-time only and cannot support deployed inventory or production mode. See
[integration adoption notes](integrations/system-functions-adoption.md) and the
[triad overview](https://github.com/Agentic-Operation/agent-standard-docs/blob/main/communication/00-triad-overview.md) in agent-standard-docs.

## Repository map

| Directory | Purpose |
|---|---|
| `spec/` | Normative Spec-444 text + annexes (migration note, cross-check manifest C1–C24, self-check, model-authority record schema) |
| `schemas/` | `bootstrap.schema.json` + environment-override schema + test vectors |
| `examples/loyalty-agent/` | Worked example `bootstrap.yaml` + per-env override files |
| `conformance-kit/` | Validators (I-0 re-based: `opendea_refs.py` + OpenDEA-only gates), test suites, CI templates, runtime integrity check |
| `api/openapi/` | Bootstrap validation + scaffold API |
| `tools/cli/` | `spec444 validate/scaffold/deploy --env <name>` CLI |
| `integrations/` | Model authority resolution, secrets backends, Sigstore hooks, per-env deploy targets |
| `integrations/catalog-reference-pins.yaml` | Consumer-owned OpenDEA catalogue pins, owner evidence and root-index declaration boundary; `system-functions-adoption.md` records the current audit disposition |
| `user-tools/` | Scaffolded project skeletons, CI templates |
| `docs/communication/` | Pointer to the canonical comms pack in [agent-standard-docs](https://github.com/Agentic-Operation/agent-standard-docs) |
| `docs/guides/` `docs/architecture/` `docs/references/` | Quickstarts, diagrams, related sources |

## Quickstart

See [docs/guides/quickstart-write-a-bootstrap.md](docs/guides/quickstart-write-a-bootstrap.md) and the
[02-onboard-your-agent](https://github.com/Agentic-Operation/agent-standard-docs/blob/main/communication/02-onboard-your-agent.md) one-pager in agent-standard-docs.

## Trust model alignment

Trust in Agentic Operations is a contextual, time-bounded, evidence-dependent and revocable decision — not a permanent property of an agent. This repository implements the **Identity and Provenance** and **Capability and Policy** aspects of the [Agentic Operations Trust Model](https://github.com/Agentic-Operation/.github/blob/main/docs/assurance/AO-TM-001-agentic-operations-trust-model.md): the bootstrap profile binds the approved model, tool/MCP servers, secrets and environment to a verifiable workload (`integrity_wrapper`, CID, per-environment inventory record), so that what executes is what was approved. A dependency, model or environment change invalidates inherited trust and triggers re-validation. Binding invariant: **Bounded Lifetime** — authority and bindings carry explicit versions and environments, never open-ended trust.

Org-level definition: the [trust model section of the organization profile](https://github.com/Agentic-Operation#the-agentic-operations-trust-model) · [AO-TM-001](https://github.com/Agentic-Operation/.github/blob/main/docs/assurance/AO-TM-001-agentic-operations-trust-model.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Branch convention `vibe/<slug>-5a1ad6`, draft PRs.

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
