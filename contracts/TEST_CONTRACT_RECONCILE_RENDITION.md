# Test contract: reconcile-rendition

Generated from delta spec only. Each test maps to one scenario. No implementation hints.

## Input model assumptions (non-binding)

- A "source" is an identifiable unit of origin for renditions.
- A "profile" defines a variant that determines whether a rendition should exist.
- A "rendition" is uniquely identifiable and can be classified as:
  - expected (should exist)
  - existing
  - stale (exists but outdated)

---

## Test 1: In sync — no discrepancies

**Scenario:** In sync — no discrepancies

**Inputs:**
- A source
- The profiles that apply to that source
- The set of renditions that should exist for that source and those profiles
- The set of renditions that currently exist for that source
- Constraint: every rendition that should exist exists; none is stale; no rendition exists that should not exist

**Action:** Run reconciliation in report-only mode.

**Expected output:**
- Outcome: source is in sync
- Reported discrepancies: zero

---

## Test 2: Missing rendition reported

**Scenario:** Missing rendition reported

**Inputs:**
- A source
- The profiles that apply to that source
- At least one rendition that should exist for that source and those profiles does not exist (i.e. it is in "should exist" but not in "currently exists")

**Action:** Run reconciliation in report-only mode.

**Expected output:**
- Outcome: source is not in sync
- Reported discrepancies: exactly one discrepancy of type "missing" for each rendition that should exist but does not

---

## Test 3: Extra rendition reported

**Scenario:** Extra rendition reported

**Inputs:**
- A source
- The profiles that apply to that source
- At least one rendition that currently exists for that source but should not exist (given those profiles)

**Action:** Run reconciliation in report-only mode.

**Expected output:**
- Outcome: source is not in sync
- Reported discrepancies: exactly one discrepancy of type "extra" for each such rendition

---

## Test 4: Stale rendition reported

**Scenario:** Stale rendition reported

**Inputs:**
- A source
- The profiles that apply to that source
- At least one rendition that exists for that source but is stale (source has changed since that rendition was produced, per the rule defined elsewhere)

**Action:** Run reconciliation in report-only mode.

**Expected output:**
- Outcome: source is not in sync
- Reported discrepancies: exactly one discrepancy of type "stale" for each such rendition

---

## Test 5: Multiple discrepancies reported

**Scenario:** Multiple discrepancies reported

**Inputs:**
- A source
- The profiles that apply to that source
- One or more missing renditions, and/or one or more extra renditions, and/or one or more stale renditions

**Action:** Run reconciliation in report-only mode.

**Expected output:**
- One reported discrepancy per missing rendition
- One reported discrepancy per extra rendition
- One reported discrepancy per stale rendition
- The list of reported discrepancies is deterministic: same inputs produce the same list

**Determinism rule:**
- For the same inputs, discrepancies and recommended actions are returned in a stable and repeatable order.

---

## Test 6: Report-only mode does not change renditions

**Scenario:** Report-only mode does not change renditions

**Inputs:**
- A source that has at least one discrepancy (missing, extra, or stale)
- The set of renditions that currently exist for that source (before the run)

**Action:** Run reconciliation in report-only mode.

**Expected output:**
- The system reports the discrepancies
- The set of renditions that exist for that source after the run is unchanged from the set before the run

---

## Test 7: Corrective mode produces recommended actions

**Scenario:** Corrective mode produces recommended actions

**Inputs:**
- A source that has at least one discrepancy (missing, extra, or stale)

**Action:** Run reconciliation in corrective mode; run completes.

**Expected output:**
- Reported discrepancies: same as in report-only mode for the same inputs
- A list of recommended corrective actions that is deterministic (same inputs produce the same list), where:
  - One action "regenerate" for each missing rendition
  - One action "regenerate" for each stale rendition
  - One action "remove" for each extra rendition
- Whether those actions are executed is not specified by this contract
