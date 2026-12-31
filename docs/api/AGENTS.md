# Maintaining the API index

Edit public docstrings in `src/agentic_os_security/`. The generator reads
the package version from `pyproject.toml` and extracts signatures from
source without importing modules.

From the repository root, run `python scripts/build_api_docs.py --write`.
Review the [generated index](index.md) and run
`python scripts/build_api_docs.py --check`. Keep the generated file in the
same change as its source.
