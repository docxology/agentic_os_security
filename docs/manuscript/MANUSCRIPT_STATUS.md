# Manuscript Status

- **Project:** agentic_os_security
- **Manuscript title:** Static Assurance for the Agentic OS Security Design Registry
- **Repo type:** Research review / prospectus repository with a maintained defensive assurance note and an archived v0.7.0 edition
- **Paper version:** `0.7.0`, declared in [config.yaml](config.yaml)
- **Revision:** Record `git rev-parse HEAD` from the sparse worktree with each build.
- **Canonical source:** `docs/manuscript/`
- **Archived edition:** root `manuscript/` (v0.7.0, retained unchanged)

## Repo type and version

`agentic_os_security` combines a Python evaluation layer with a maintained
defensive design assurance note. The note and the archived root manuscript
both declare paper version `0.7.0`. Only the archived review has a configured
DOI. Check the provenance input paths to identify which text was built.

## Scope

This status covers the maintained note under `docs/manuscript/`: its numbered
sections, configuration, preamble, and bibliography, plus the local
trust-domain registry verification. It does not certify the archived v0.7.0
edition, the repository's full publication record, or a new release.

## Sections

`00_abstract.md`, `01_design.md`, `02_verification.md`, `03_scope.md`, and
`99_references.md` (the generated reference list). See
[`README.md`](README.md#sections).

## Evidence

- Local registry replay and scoped tests:
  [`../verification/README.md`](../verification/README.md).
- The registry source is `src/agentic_os_security/trust_domains.py`.
- The [local file inventory](../verification/archive_inventory.py) checks the two
  README records against the committed PDF and manifest. It cannot verify the
  external deposit or its ZIP.
- Render and validation: pinned Template revision
  `87704feae0a4490ef7dad9c931d268e8c30273c2`, stages 03 and 04.
- Archived edition provenance and artifact hashes:
  [`README.md`](README.md#published-pdf-and-historical-receipt) and
  [`CITATION.cff`](../../CITATION.cff).

The local check verifies design records and consistency; it is not a security
evaluation, penetration test, or publication receipt.

## Duplicate and generated directories

- Root `manuscript/` is the archived v0.7.0 publication source. It remains in
  place because repository code, tests, and the claim ledger resolve that path;
  it is not the maintained manuscript. Documented in
  [`README.md`](README.md#editions-and-archive).
- `output/manuscript/` is generated render staging and is not source.
- `docs/manuscript/` is the only maintained manuscript tree.

## Publication decision

From `docs/manuscript/config.yaml`, the maintained note declares only
`publication.repository_url` and `publication.repository_label`; it declares no
DOI, venue, volume, pages, or publication year. The separate archived edition's
`manuscript/config.yaml` records its own DOI `10.5281/zenodo.22754352` and
version `0.7.0`. This file repeats configured values only and invents no venue,
DOI, or release state.
