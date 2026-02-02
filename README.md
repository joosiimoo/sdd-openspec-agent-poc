# SDD OpenSpec Agent PoC

**Spec-driven development with OpenSpec and AI agents — proof of concept.**

This repository demonstrates an experimental workflow where AI coding assistants (e.g. Cursor) implement features from structured OpenSpec artifacts: proposals, specs, and tasks. The codebase includes a **reconcile-rendition** module as the first implemented capability.

## What's in this repo

- **`reconcile_rendition`** — Python library that compares expected vs actual renditions for a source and reports discrepancies (missing, extra, stale). Supports report-only (audit) and corrective modes.
- **OpenSpec workflow** — `openspec/` contains specs, archived changes, and config for spec-driven development.
- **Contracts & tests** — Behavior specified by contract documents and validated by pytest.

## Quick start

```bash
# Install dependencies (dev)
pip install -e ".[dev]"

# Run tests
pytest
```

## Structure

```
├── src/reconcile_rendition/   # Core reconciliation logic
├── tests/                     # Pytest tests
├── openspec/
│   ├── specs/                 # Main specs (rendition, etc.)
│   ├── changes/               # Active and archived changes
│   └── config.yaml            # OpenSpec config
├── contracts/                 # Behavioral contracts
└── .cursor/                   # Cursor skills and commands for OpenSpec workflow
```

## OpenSpec workflow

This project uses the **experimental artifact workflow** with OpenSpec:

1. **New change** — Create a change with proposal → design → spec → tasks.
2. **Apply** — Implement tasks and sync to main specs.
3. **Verify** — Check implementation against artifacts.
4. **Archive** — Finalize and archive the change.

Cursor skills in `.cursor/skills/` support these steps (e.g. `openspec-new-change`, `openspec-apply-change`, `openspec-archive-change`).

## License

MIT
