# Verification — Agentic Security and Operating Systems

Run the checks below locally in a clean checkout. A workflow definition alone
does not establish that the repository runs it on pushes or pull requests.
Use a successful run for the revision under review as evidence of remote CI.

```bash
uv sync --locked --extra dev
uv run --no-sync pytest --cov=src --cov-fail-under=90 -q
python scripts/check_versioning.py --root .
python scripts/build_api_docs.py --check
python scripts/render_manuscript.py --root . --validate-only
python scripts/check_compliance.py --root .
```

| Surface | Verified by |
| --- | --- |
| Repository tests | `uv run --no-sync pytest --cov=src --cov-fail-under=90 -q` |
| CI workflow definition | [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) |
| Manuscript sources | `python scripts/render_manuscript.py --root . --validate-only` (and render/check when applicable) |
| API docs freshness | `python scripts/build_api_docs.py --check` |
| Version consistency | `python scripts/check_versioning.py --root .` |
| Standard conformance | `python scripts/check_compliance.py --root .` |

## What this proves

The checks establish that the code tests pass in the documented environment,
that `docs/manuscript/` sources are complete and have no unresolved
placeholders, that `docs/api/index.md` matches the generated source index,
and that the planned development version agrees across package metadata,
citation, maintained note and changelog. The version tests also check the
archived review’s DOI and version against the retained publication metadata. They do not independently validate scientific claims or external
services; repository-specific evidence and limitations live in `docs/` and the
manuscript.
