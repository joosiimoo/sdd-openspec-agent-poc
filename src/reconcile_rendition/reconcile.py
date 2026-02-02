"""Reconciliation logic for renditions."""

from typing import Iterable


def reconcile(
    source: str,
    profiles: Iterable[str],
    expected: set[str],
    actual: set[str],
    stale: set[str] | None = None,
    mode: str = "report_only",
) -> dict:
    """
    Compare expected vs actual renditions for a source, report discrepancies.

    Args:
        source: Source identifier (unused in logic).
        profiles: Profiles that apply (unused in logic; expected is provided directly).
        expected: Rendition IDs that should exist.
        actual: Rendition IDs that currently exist.
        stale: Rendition IDs that exist and are stale (subset of actual ∩ expected).
        mode: 'report_only' or 'corrective'.

    Returns:
        {
            "outcome": "in_sync" | "not_in_sync",
            "discrepancies": [{"type": "missing"|"extra"|"stale", "rendition_id": str}, ...],
            "actions": [{"action": "regenerate"|"remove", "rendition_id": str}, ...]  # only if mode=="corrective"
        }
    """
    stale = stale or set()
    expected = set(expected)
    actual = set(actual)

    missing = expected - actual
    extra = actual - expected
    stale_set = (actual & expected) & stale

    discrepancies = []
    for rid in sorted(missing):
        discrepancies.append({"type": "missing", "rendition_id": rid})
    for rid in sorted(extra):
        discrepancies.append({"type": "extra", "rendition_id": rid})
    for rid in sorted(stale_set):
        discrepancies.append({"type": "stale", "rendition_id": rid})

    outcome = "in_sync" if not discrepancies else "not_in_sync"
    result: dict = {"outcome": outcome, "discrepancies": discrepancies}

    if mode == "corrective":
        actions = []
        for rid in sorted(missing):
            actions.append({"action": "regenerate", "rendition_id": rid})
        for rid in sorted(stale_set):
            actions.append({"action": "regenerate", "rendition_id": rid})
        for rid in sorted(extra):
            actions.append({"action": "remove", "rendition_id": rid})
        result["actions"] = actions

    return result
