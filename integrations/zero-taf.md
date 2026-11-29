# Integration: Agent Bootstrap Management ↔ Zero-TAF

**Status:** Proposed integration note (lodged by the Zero-TAF programme, 2026-11-29; adoption is the owner's call)
**Provenance:** Zero-TAF Wave 6 binding programme — record: CR-ZTAF-007 in [`Zero-TAF/ztaf-governance`](https://github.com/Zero-TAF/ztaf-governance); binding assertions: [`Zero-TAF/ztaf-bindings/blob/main/mappings/agentic-operation.md`](https://github.com/Zero-TAF/ztaf-bindings/blob/main/mappings/agentic-operation.md)

## What this integration is

Bootstrap **onboards an agent into the operating model**. Zero-TAF — the sibling trust framework — realises onboarding as **constituting the agent's authority**: the bootstrap flow issues the agent's signed mandate as a strict attenuation of an organisational root, registers it, and lands the agent shadow-marked until its behaviour is proven.

Direction of authority is one-way from each side: Spec-444 owns the bootstrap flow; Zero-TAF owns the trust semantics it can invoke.

## The mapping (implemented and demonstrated)

| Bootstrap concept | Zero-TAF realisation | Reference |
|---|---|---|
| Onboarding | Chain issuance: organisational root → agent mandate, strictly attenuating, offline-verifiable | ZT-NM-MAN-4..5 |
| Initialization | Registry entry (mandate binding, subject, required grade) + grade-register entry | ZT-NM-ASM-2 |
| Alignment with the operating model | **Shadow-first**: the agent lands at TG-1 (observe-only); it grades up only through evidence (must-fail runs, behavioural baseline) | ZT-NM-ENF-8, ZT-NM-ASM-3 |
| Leaving / losing trust | Revocation propagating down-chain, effective before the next action | ZT-NM-MAN-6, ZT-SEC-7 |

Reference implementation: [`Zero-TAF/ztaf-reference-harness`](https://github.com/Zero-TAF/ztaf-reference-harness) — `ztaf_harness/ao.py` (`bootstrap`); demonstrations: [`Zero-TAF/ztaf-examples`](https://github.com/Zero-TAF/ztaf-examples) (both exemplars bootstrap this way and regenerate byte-identically).

## The security property this gives onboarding

Onboarding stops being paperwork and becomes a verified act: the agent that finishes bootstrap holds a cryptographic mandate that (a) descends from a named human originator, (b) cannot exceed its issuer's authority, (c) expires, and (d) starts with no enforcement trust until evidence earns it. Revocation of any ancestor immediately silences the descendant.

## Future extension (via the bootstrap spec's own process)

A normative `trust` stage in the bootstrap flow (chain issuance + registry anchoring as a bootstrap step, with the resulting mandate reference returned to the caller) is the natural deepening — recorded here as an integration note only; the normative change belongs to Spec-444's own change process.
