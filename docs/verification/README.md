# Verify the defensive assurance note

The note checks the [trust-domain registry](../../src/agentic_os_security/trust_domains.py)
and its [structural tests](../../tests/test_trust_domains.py). The JSON inventory
and chart come from the same category counts. These describe design records.
They provide no evidence of enforcement on a deployed system.

## Isolate the maintained note

Create a fresh sparse worktree of the revision being checked. The pinned
renderer would otherwise select the historical review at the repository root.
The generated note also reuses filenames from the archived output. Keep the
two builds separate.

```bash
proof=/absolute/path/to/agentic_os_security
template=/absolute/path/to/template
set -eu
git worktree add --detach --no-checkout "$proof" HEAD
git -C "$proof" sparse-checkout set --no-cone --stdin <<'PATHS'
/*
!/*/
/docs/
/src/agentic_os_security/trust_domains.py
/tests/test_trust_domains.py
PATHS
git -C "$proof" checkout --detach HEAD
```

## Prepare the local evidence

Run the following steps in one shell with matplotlib and pytest installed.
The checkout timestamp supplies the same `SOURCE_DATE_EPOCH` convention as
`src/agentic_os_security/build_clock.py`. Setting `FORCE_SOURCE_DATE` lets
TeX use the commit date on the cover even when a build crosses midnight.

```bash
cd "$proof"
export TZ=UTC
export SOURCE_DATE_EPOCH="$(git log -1 --format=%ct HEAD)"
export FORCE_SOURCE_DATE=1
python docs/verification/replay_registry.py
python docs/verification/archive_inventory.py
PYTHONPATH="$PWD/src" PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  python -m pytest -c /dev/null --noconftest tests/test_trust_domains.py \
  docs/verification/test_archive_inventory.py
```

The registry replay writes `output/data/defensive_registry_check.json`
and `output/figures/defensive_registry_inventory.png`. Template also checks
the [historical file table](../manuscript/README.md#published-pdf-and-historical-receipt)
in the manuscript README. The [inventory step](archive_inventory.py) reads
the tracked PDF from Git and the separate PDF entry in the committed artifact
manifest. It checks each local size and SHA-256 against the table and writes
`output/data/archive_file_inventory.json` once in the sparse checkout.
It does not download or authenticate the external deposit or ZIP.

## Build and validate

Use a clean checkout of [docxology/template at 87704fe](https://github.com/docxology/template/tree/87704feae0a4490ef7dad9c931d268e8c30273c2)
with its Python, Pandoc and LaTeX environment ready. In the same shell,
register the sparse worktree in an unused project slot.

```bash
cd "$template"
test "$(git rev-parse HEAD)" = 87704feae0a4490ef7dad9c931d268e8c30273c2 || exit 1
mkdir -p projects/working
slot=projects/working/agentic_os_security
if [ -e "$slot" ] || [ -L "$slot" ]; then exit 1; fi
ln -s "$proof" "$slot"
uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/agentic_os_security
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/agentic_os_security
```

In the sparse worktree inspect `output/pdf/agentic_os_security_combined.pdf`,
`output/web/index.html`, `output/reports/validation_report.json` and
`output/reports/rendered_provenance.json`. Confirm that the ordered inputs
are the five numbered sections under `docs/manuscript/`. The published
review retains its own [source](../../manuscript/) and
[citation record](../../CITATION.cff).
