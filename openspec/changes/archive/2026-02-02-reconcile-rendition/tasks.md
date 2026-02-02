# Tasks — reconcile-rendition

Derived exclusively from the approved Test Contract.
No design or implementation decisions are made here.

## Task Group 1 — Sync state and discrepancy reporting (report-only mode)

### Task 1.1 — In-sync outcome when no discrepancies
- Description: When given a source, its applicable profiles, the set of renditions that should exist, and the set that currently exist, and every rendition that should exist exists, none is stale, and no rendition exists that should not exist, the system must report outcome "source is in sync" and zero discrepancies when reconciliation is run in report-only mode.
- Covers tests: In sync — no discrepancies

### Task 1.2 — Missing renditions reported
- Description: When at least one rendition that should exist for the source and profiles does not exist, the system must report outcome "source is not in sync" and exactly one discrepancy of type "missing" for each such rendition when reconciliation is run in report-only mode.
- Covers tests: Missing rendition reported

### Task 1.3 — Extra renditions reported
- Description: When at least one rendition that currently exists for the source should not exist given the applicable profiles, the system must report outcome "source is not in sync" and exactly one discrepancy of type "extra" for each such rendition when reconciliation is run in report-only mode.
- Covers tests: Extra rendition reported

### Task 1.4 — Stale renditions reported
- Description: When at least one rendition that exists for the source is stale (source has changed since that rendition was produced, per the rule defined elsewhere), the system must report outcome "source is not in sync" and exactly one discrepancy of type "stale" for each such rendition when reconciliation is run in report-only mode.
- Covers tests: Stale rendition reported

### Task 1.5 — Multiple discrepancies and deterministic ordering
- Description: When there are one or more missing renditions and/or one or more extra renditions and/or one or more stale renditions, the system must report one discrepancy per missing, one per extra, and one per stale when reconciliation is run in report-only mode; the list of reported discrepancies must be deterministic (same inputs produce the same list).
- Covers tests: Multiple discrepancies reported

## Task Group 2 — Report-only mode does not change renditions

### Task 2.1 — Renditions unchanged after report-only run
- Description: When reconciliation is run in report-only mode for a source that has at least one discrepancy, the system must report the discrepancies and the set of renditions that exist for that source after the run must be unchanged from the set before the run.
- Covers tests: Report-only mode does not change renditions

## Task Group 3 — Corrective mode output

### Task 3.1 — Same discrepancies in corrective mode
- Description: When reconciliation is run in corrective mode for a source with at least one discrepancy and the run completes, the system must report the same discrepancies as would be reported in report-only mode for the same inputs.
- Covers tests: Corrective mode produces recommended actions

### Task 3.2 — Deterministic recommended corrective actions
- Description: When reconciliation is run in corrective mode for a source with at least one discrepancy and the run completes, the system must produce a deterministic list of recommended corrective actions: one "regenerate" for each missing rendition, one "regenerate" for each stale rendition, and one "remove" for each extra rendition.
- Covers tests: Corrective mode produces recommended actions
