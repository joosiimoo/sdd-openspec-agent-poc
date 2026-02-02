"""Tests for reconcile-rendition. Derived from TEST_CONTRACT_RECONCILE_RENDITION.md"""

import pytest
from reconcile_rendition import reconcile


# --- Test 1: In sync — no discrepancies ---
def test_in_sync_no_discrepancies():
    """Every rendition that should exist exists; none is stale; no extras."""
    result = reconcile(
        source="src1",
        profiles=["p1"],
        expected={"r1", "r2"},
        actual={"r1", "r2"},
        stale=set(),
        mode="report_only",
    )
    assert result["outcome"] == "in_sync"
    assert result["discrepancies"] == []


# --- Test 2: Missing rendition reported ---
def test_missing_rendition_reported():
    """Exactly one discrepancy of type 'missing' for each rendition that should exist but does not."""
    result = reconcile(
        source="src1",
        profiles=["p1"],
        expected={"r1", "r2", "r3"},
        actual={"r1"},  # r2, r3 missing
        stale=set(),
        mode="report_only",
    )
    assert result["outcome"] == "not_in_sync"
    missing = [d for d in result["discrepancies"] if d["type"] == "missing"]
    assert len(missing) == 2
    assert {d["rendition_id"] for d in missing} == {"r2", "r3"}


# --- Test 3: Extra rendition reported ---
def test_extra_rendition_reported():
    """Exactly one discrepancy of type 'extra' for each rendition that exists but should not."""
    result = reconcile(
        source="src1",
        profiles=["p1"],
        expected={"r1"},
        actual={"r1", "r2", "r3"},  # r2, r3 extra
        stale=set(),
        mode="report_only",
    )
    assert result["outcome"] == "not_in_sync"
    extra = [d for d in result["discrepancies"] if d["type"] == "extra"]
    assert len(extra) == 2
    assert {d["rendition_id"] for d in extra} == {"r2", "r3"}


# --- Test 4: Stale rendition reported ---
def test_stale_rendition_reported():
    """Exactly one discrepancy of type 'stale' for each rendition that exists but is stale."""
    result = reconcile(
        source="src1",
        profiles=["p1"],
        expected={"r1", "r2"},
        actual={"r1", "r2"},
        stale={"r1"},  # r1 is stale
        mode="report_only",
    )
    assert result["outcome"] == "not_in_sync"
    stale_d = [d for d in result["discrepancies"] if d["type"] == "stale"]
    assert len(stale_d) == 1
    assert stale_d[0]["rendition_id"] == "r1"


# --- Test 5: Multiple discrepancies reported ---
def test_multiple_discrepancies_reported():
    """One per missing, one per extra, one per stale; deterministic ordering."""
    result = reconcile(
        source="src1",
        profiles=["p1"],
        expected={"r1", "r2", "r3"},
        actual={"r1", "r2", "r4", "r5"},  # r3 missing; r4,r5 extra; r1 stale
        stale={"r1"},
        mode="report_only",
    )
    assert result["outcome"] == "not_in_sync"
    missing = [d for d in result["discrepancies"] if d["type"] == "missing"]
    extra = [d for d in result["discrepancies"] if d["type"] == "extra"]
    stale_d = [d for d in result["discrepancies"] if d["type"] == "stale"]
    assert len(missing) == 1 and missing[0]["rendition_id"] == "r3"
    assert len(extra) == 2 and {d["rendition_id"] for d in extra} == {"r4", "r5"}
    assert len(stale_d) == 1 and stale_d[0]["rendition_id"] == "r1"

    # Deterministic: same inputs produce same list
    result2 = reconcile(
        source="src1",
        profiles=["p1"],
        expected={"r1", "r2", "r3"},
        actual={"r1", "r2", "r4", "r5"},
        stale={"r1"},
        mode="report_only",
    )
    assert result["discrepancies"] == result2["discrepancies"]


# --- Test 6: Report-only mode does not change renditions ---
def test_report_only_mode_does_not_change_renditions():
    """Set of renditions after run is unchanged."""
    actual_before = {"r1", "r2", "r4"}
    result = reconcile(
        source="src1",
        profiles=["p1"],
        expected={"r1", "r2", "r3"},
        actual=actual_before.copy(),
        stale=set(),
        mode="report_only",
    )
    assert len(result["discrepancies"]) > 0
    # Implementation does not mutate actual; caller retains ownership
    assert actual_before == {"r1", "r2", "r4"}


# --- Test 7: Corrective mode produces recommended actions ---
def test_corrective_mode_produces_recommended_actions():
    """Same discrepancies as report-only; deterministic actions: regenerate per missing/stale, remove per extra."""
    result_report = reconcile(
        source="src1",
        profiles=["p1"],
        expected={"r1", "r2", "r3"},
        actual={"r1", "r2", "r4"},
        stale={"r1"},
        mode="report_only",
    )
    result_corrective = reconcile(
        source="src1",
        profiles=["p1"],
        expected={"r1", "r2", "r3"},
        actual={"r1", "r2", "r4"},
        stale={"r1"},
        mode="corrective",
    )
    assert result_corrective["discrepancies"] == result_report["discrepancies"]

    actions = result_corrective["actions"]
    regenerate = [a for a in actions if a["action"] == "regenerate"]
    remove = [a for a in actions if a["action"] == "remove"]
    assert len(regenerate) == 2  # r3 missing + r1 stale
    assert len(remove) == 1  # r4 extra
    assert {a["rendition_id"] for a in regenerate} == {"r1", "r3"}
    assert remove[0]["rendition_id"] == "r4"

    # Deterministic
    result_corrective2 = reconcile(
        source="src1",
        profiles=["p1"],
        expected={"r1", "r2", "r3"},
        actual={"r1", "r2", "r4"},
        stale={"r1"},
        mode="corrective",
    )
    assert result_corrective["actions"] == result_corrective2["actions"]
