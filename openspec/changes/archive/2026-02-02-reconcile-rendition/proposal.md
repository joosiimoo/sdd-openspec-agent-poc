## Why

Renditions (derived assets) can drift from source or expected state—e.g. missing after a new profile, stale after source update, or inconsistent metadata. We need a defined way to detect and correct that drift so systems can rely on rendition completeness and correctness.

## What Changes

- Add a **reconcile-rendition** capability: compare current renditions to source/expectations and report or fix gaps.
- Define what “in sync” means (e.g. which profiles, formats, metadata) and how to detect missing, extra, or stale renditions.
- Support reporting only (audit) and optionally corrective actions (e.g. trigger regeneration or cleanup).

## Capabilities

### New Capabilities

- `reconcile-rendition`: Compare actual renditions to expected set (from source + profiles), report discrepancies, and optionally reconcile (regenerate or remove) to bring state in line.

### Modified Capabilities

- *(none — no existing specs yet)*

## Impact

- New or extended services/APIs that perform reconciliation (batch or on-demand).
- Possible integration with ingestion, transcoding, or asset pipelines that produce renditions.
- Storage/registry where renditions are listed or tracked may need query support for reconciliation.
