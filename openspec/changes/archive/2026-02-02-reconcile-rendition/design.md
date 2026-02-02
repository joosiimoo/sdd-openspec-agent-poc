# Design: reconcile-rendition

## Context

Renditions are derived assets produced from a source (e.g. transcoded media, resized images). They can drift from what is expected—missing (e.g. after a new profile is added), stale (source updated but rendition not), or inconsistent (e.g. wrong metadata). The reconcile-rendition capability exists to detect that drift and optionally correct it so systems can rely on rendition completeness and correctness.

**Stakeholders:** Systems or operators that need to audit or fix rendition state. Pipelines that produce or consume renditions.

**Constraint:** Design describes conceptual structure and business rules only. No storage schema, no APIs, no implementation.

---

## Entities (conceptual)

The following exist as concepts only. No tables or classes are implied.

| Entity | Definition |
|--------|------------|
| **Source** | The asset from which renditions are derived. The logical origin; one source may have many renditions. |
| **Rendition** | A derived asset produced from a source (e.g. a specific format, resolution, or profile). Identified in relation to a source and to the profile/format that produced it. |
| **Profile** | A named rule set that defines *which* renditions are expected for a source (e.g. which formats, resolutions, or variants). Profiles drive the “expected set.” |
| **Expected set** | For a given source and a given set of profiles, the set of renditions that *should* exist. Derived from source + profiles; not stored per se but computed for reconciliation. |
| **Actual set** | The set of renditions that currently exist for a source (as observed by whatever system performs reconciliation). |
| **Discrepancy** | A difference between expected and actual: missing rendition, extra rendition, or stale rendition (as defined below). |

---

## Source of truth vs user-declared

| What | Role |
|------|------|
| **Source** | Source of truth for “this asset exists and is the origin.” Authority for identity and, where applicable, for “last updated” or version used to derive renditions. |
| **Profiles** | User-declared (or system-declared configuration). They define *what* renditions are expected. Not derived from source content; they are policy or configuration. |
| **Expected set** | Derived: computed from source + profiles. Not stored as primary data; it is the result of applying profiles to the source. |
| **Actual set** | Observed state: what the reconciliation process reads from the system that lists or stores renditions. Authoritative for “what exists right now.” |
| **“In sync”** | A judgment: actual set matches expected set per the rules below. No separate stored “sync” flag; sync is the outcome of a comparison. |

---

## “In sync” (business definition)

A source is **in sync** when, for the profiles that apply to it:

1. **No missing renditions:** Every rendition in the expected set has a corresponding rendition in the actual set (same logical profile/format/variant, and considered current—see “stale”).
2. **No extra renditions (optional):** If the reconciliation scope includes “no extras,” then every rendition in the actual set belongs to the expected set; otherwise “extra” renditions do not break “in sync.”
3. **No stale renditions:** A rendition in the actual set is **stale** if the source has changed (e.g. newer version or updated content) since that rendition was produced, and the reconciliation rules treat “source changed” as requiring refresh. “In sync” implies no such stale renditions.

**Explicit:** “In sync” is defined only over the profiles that apply to that source. Profiles not applied to the source do not affect sync. What “source has changed” means (e.g. version, timestamp, checksum) is a reconciliation rule, not defined here; the design only requires that the concept exist so that “stale” can be defined.

---

## Goals / Non-Goals

**Goals:**

- Define the conceptual model (entities, source of truth vs declared, meaning of “in sync”) so that specs can define reconciliation behavior without ambiguity.
- Support two modes reflected in the proposal: **report only** (audit: compare expected vs actual, report discrepancies) and **corrective** (same comparison, plus optional actions: trigger regeneration for missing/stale, trigger removal for extra where in scope).
- Leave open *who* runs reconciliation (batch, on-demand, which service) and *where* profiles and actual state live; the design only defines the concepts and the “in sync” criteria.

**Non-Goals (explicitly out of scope):**

- **Storage schema:** No tables, indexes, or persistence design.
- **APIs and protocols:** No endpoints, request/response shapes, or transport.
- **Implementation:** No code, classes, or algorithms.
- **Tests:** No test cases or test strategy.
- **Profile format:** How profiles are expressed (e.g. DSL, config, UI) is out of scope; only the concept “profile defines expected set” is in scope.
- **Auth, rate limits, scale:** Out of scope.
- **Migration or rollback:** No deployment or migration plan in this design.
- **Definition of “source changed”:** The design acknowledges that “stale” depends on “source has changed” but does not define how that is determined; that belongs in specs or configuration.

---

## Decisions

1. **“In sync” is computed, not stored.** Sync is the result of comparing expected set (source + profiles) to actual set. There is no stored “is_synced” flag; any such flag would be a cache or outcome of a past run, not the definition of sync.

2. **Profiles are the sole declarative input for “expected set.”** The expected set is entirely determined by source identity + the profiles that apply. No other implicit rules (e.g. “all formats ever used”) are part of the design unless specified elsewhere.

3. **Extras are optional for “in sync.”** Whether “extra” renditions (in actual but not in expected) break “in sync” is a scope choice. The design allows either: “in sync” = expected ⊆ actual and no stale, or “in sync” = expected = actual (no extras). Specs must state which applies.

4. **Report vs corrective is a mode, not a new entity.** The same comparison (expected vs actual) supports both audit-only and corrective runs. Corrective actions (regenerate, remove) are operations that follow from the same discrepancy list; no separate conceptual model.

5. **Stale is defined relative to “source changed.”** The design does not fix how “source changed” is detected (version, timestamp, hash, etc.). That is left to specs or configuration so different systems can plug in their own rule.

---

## Risks / Trade-offs

| Risk | Mitigation |
|------|------------|
| Ambiguity in “which profiles apply to a source” | Specs must define how profile–source association is determined (e.g. by type, tenant, tag). Design only states that “in sync” is per applying profiles. |
| “Stale” depends on undefined “source changed” | Specs or configuration must define the rule. Design explicitly leaves it out of scope to avoid inventing behavior. |
| Report vs corrective scope creep | Non-Goals explicitly exclude implementation; corrective “how” (who triggers, idempotency, ordering) belongs in specs. |
