# rendition Specification

## Purpose
TBD - created by archiving change reconcile-rendition. Update Purpose after archive.
## Requirements
### Requirement: reconcile-rendition

The system SHALL compare the renditions that currently exist for a source to the renditions that should exist for that source (given the profiles that apply to the source) and SHALL report every difference. The system SHALL support a report-only mode (audit) and a corrective mode. In report-only mode the system SHALL NOT change any rendition. In corrective mode the system SHALL produce a list of recommended corrective actions (one "regenerate" per missing or stale rendition, one "remove" per extra rendition); whether those actions are executed is not defined by this spec.

A source is **in sync** when: every rendition that should exist exists, no such rendition is stale, and no rendition exists that should not exist (no extras). A **missing** rendition is one that should exist but does not. An **extra** rendition is one that exists but should not (given the profiles that apply). A **stale** rendition is one that exists but was produced from an older version of the source (how "source has changed" is determined is defined elsewhere).

**The system does NOT:**
- Define how profiles are associated with a source (that is defined elsewhere).
- Define how "source has changed" is detected for staleness (that is defined elsewhere).
- Guarantee that after one corrective run all renditions are in sync (e.g. regeneration may complete later).
- Create or modify the source; only renditions are in scope.
- Change any rendition in report-only mode.

---

#### Scenario: In sync — no discrepancies

- **GIVEN** a source, the profiles that apply to it, the set of renditions that should exist for that source and those profiles, and the set of renditions that currently exist for that source
- **AND** every rendition that should exist exists, none of them is stale, and no rendition exists that should not exist
- **WHEN** reconciliation is run (report-only mode)
- **THEN** the outcome is: the source is in sync, and the system reports zero discrepancies

---

#### Scenario: Missing rendition reported

- **GIVEN** a source, the profiles that apply to it, and at least one rendition that should exist for that source and those profiles does not exist
- **WHEN** reconciliation is run (report-only mode)
- **THEN** the outcome is: the source is not in sync, and the system reports exactly one discrepancy of type "missing" for each such rendition

---

#### Scenario: Extra rendition reported

- **GIVEN** a source, the profiles that apply to it, and at least one rendition that currently exists for that source but should not exist (given those profiles)
- **WHEN** reconciliation is run (report-only mode)
- **THEN** the outcome is: the source is not in sync, and the system reports exactly one discrepancy of type "extra" for each such rendition

---

#### Scenario: Stale rendition reported

- **GIVEN** a source, the profiles that apply to it, and at least one rendition that exists for that source but is stale (the source has changed since that rendition was produced, per the rule defined elsewhere)
- **WHEN** reconciliation is run (report-only mode)
- **THEN** the outcome is: the source is not in sync, and the system reports exactly one discrepancy of type "stale" for each such rendition

---

#### Scenario: Multiple discrepancies reported

- **GIVEN** a source and the profiles that apply to it, and there are one or more missing renditions, and/or one or more extra renditions, and/or one or more stale renditions
- **WHEN** reconciliation is run (report-only mode)
- **THEN** the outcome is: the system reports one discrepancy per missing, one per extra, and one per stale; the list of reported discrepancies is deterministic (same inputs produce the same list)

---

#### Scenario: Report-only mode does not change renditions

- **GIVEN** a source that has at least one discrepancy (missing, extra, or stale)
- **WHEN** reconciliation is run in report-only mode
- **THEN** the system reports the discrepancies, and the set of renditions that exist for that source is unchanged after the run

---

#### Scenario: Corrective mode produces recommended actions

- **GIVEN** a source that has at least one discrepancy (missing, extra, or stale), and reconciliation is run in corrective mode
- **WHEN** the run completes
- **THEN** the system reports the same discrepancies as in report-only mode, and the system produces a deterministic list of recommended corrective actions: one "regenerate" for each missing rendition, one "regenerate" for each stale rendition, and one "remove" for each extra rendition; whether those actions are executed is not defined by this spec

