# Defensive design assurance note

This directory is the canonical manuscript source for the maintained defensive
design assurance note. It carries numbered Pandoc-Markdown sections, its
`config.yaml`, `preamble.md`, and `references.bib`. The separately published
v0.7.0 review remains an archived edition under the root `manuscript/`
directory; see [Editions and archive](#editions-and-archive). The
[`MANUSCRIPT_STATUS.md`](MANUSCRIPT_STATUS.md) records the scope, revision,
evidence, and configured publication decision.

## Sections

| File | Role |
| --- | --- |
| [`00_abstract.md`](00_abstract.md) | Abstract |
| [`01_design.md`](01_design.md) | Defensive design under review |
| [`02_verification.md`](02_verification.md) | Local verification of the design registry |
| [`03_scope.md`](03_scope.md) | Scope, provenance, and limits |
| [`99_references.md`](99_references.md) | Generated reference list from `references.bib` |

Read the [abstract](00_abstract.md), [defensive design](01_design.md),
[local verification](02_verification.md), and [scope and provenance](03_scope.md).
[Reproduction instructions](../verification/README.md) cover the local check and
the pinned PDF and HTML build.

## Render

The note renders through the pinned shared Template, not through project-local
LaTeX. Start from a clean checkout in a directory that the Template can
register, with its Python environment plus Pandoc, pandoc-crossref, XeLaTeX, and
BibTeX on `PATH`. Use the pinned Template source at revision
`87704feae0a4490ef7dad9c931d268e8c30273c2`.

```bash
export PROJECT_ROOT="$(pwd -P)"
export TEMPLATE_ROOT=/path/to/template
git -C "$TEMPLATE_ROOT" rev-parse HEAD   # must match the pin above
mkdir -p "$TEMPLATE_ROOT/projects/working"
ln -s "$PROJECT_ROOT" "$TEMPLATE_ROOT/projects/working/agentic_os_security"
cd "$TEMPLATE_ROOT"
uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/agentic_os_security
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/agentic_os_security
```

The combined PDF appears at `output/pdf/agentic_os_security_combined.pdf`,
the combined HTML at `output/web/index.html`, and the validation/provenance
reports at `output/reports/`. The full sparse-worktree recipe, including the
registry replay and scoped tests, is in
[`../verification/README.md`](../verification/README.md).

## Published PDF and historical receipt

The standalone PDF in the v0.7.0 deposit matches the tracked PDF. The PDF
inside the same deposit's ZIP is a different retained build. The historical
artifact manifest identifies the ZIP's PDF.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Standalone deposited and tracked PDF | 4,174,222 | `f6705f50bb2101ea46b2b4cbb13ba2127e20a7010708d3a4c9161fc1a95a78ce` |
| PDF inside the deposited ZIP | 4,171,493 | `7fe9f0c600c9815d8689f02ee7d9d450422230e99e4a218d4c63b5df50a7df7e` |

The ZIP preserves the staged manuscript sections from that build. Three
authored source files in the repository differ from the historical source
hashes. The retained receipt applies to its own build. The local build
described above covers the defensive assurance note.

## Editions and archive

- **Maintained note (canonical):** `docs/manuscript/` — this directory. Its
  `config.yaml` records no DOI and no venue; it is a bounded design-assurance
  note, not a new deposit.
- **Archived v0.7.0 edition:** root [`manuscript/`](../../manuscript/) — the
  distinct 18-section publication source for *Agentic Security and Operating
  Systems* (v0.7.0). It is preserved in place with its published artifact links
  because repository code, tests, and the claim ledger still resolve that path.
  It is historical source, not the active manuscript and not a second
  maintained tree.
- **Generated staging:** `output/manuscript/` — resolved/hydrated render input.
  Never edit or treat as source.

The pinned renderer gives a root `manuscript/` directory precedence in a full
checkout. The maintained note's
[verification guide](../verification/README.md) avoids that collision by
selecting `docs/` explicitly in a sparse worktree. The root edition's `config.yaml`
is the source of its own identity, including DOI `10.5281/zenodo.22754352` as
recorded there; this maintained note makes no such claim.

## Public-repository standard

Manuscript sources are validated with `scripts/render_manuscript.py --root . --validate-only`, and the ordered `files` list in `config.yaml` is the standard entry point. The local registry verification guide remains at `docs/verification/README.md`.
