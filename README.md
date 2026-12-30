# Agentic Security and Operating Systems

**A Deep Review and Prospectus of OpSec, Cognitive Security, and Agentic Cyber Security in the Emerging Present and Future**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22754352.svg)](https://doi.org/10.5281/zenodo.22754352)
[![Zenodo record](https://img.shields.io/badge/Zenodo-22754352-blue)](https://zenodo.org/records/22754352)
![License](https://img.shields.io/badge/license-MIT-green)
![Version](https://img.shields.io/badge/version-0.7.0-purple)

**Daniel Ari Friedman** · Active Inference Institute · [ORCID 0000-0001-6232-9096](https://orcid.org/0000-0001-6232-9096)

**Cite:** Friedman, Daniel Ari (2026). *Agentic Security and Operating Systems* (v0.7.0). Zenodo. https://doi.org/10.5281/zenodo.22754352

> **The one-paragraph version.** AI agents now hold genuine system authority: they execute code, touch credentials, open egress, parse hostile documents, and often initiate or approve changes to the infrastructure they run on. This review examines what that shift does to operating-system security through two failure paths — **exploitation** (an attacker crosses a boundary) and **authorized misuse** (an attacker persuades an agent to use its legitimate access; no kernel exploit required). Twenty-four operating systems are evaluated against **nine security properties** (216 stance cells, no numeric scores), anchored by deep reviews of Qubes OS and NixOS, and extended into three domains: **cognitive security** (the authorized-misuse surface), **operator OpSec**, and **agent-orchestration security**. The composition thesis: Qubes-like containment + Nix-like reproducibility + verified boot + capability-limited agents — one design target, not one product.

**Published:** [Zenodo record 22754352](https://zenodo.org/records/22754352) · [DOI 10.5281/zenodo.22754352](https://doi.org/10.5281/zenodo.22754352) · 64-page PDF with graphical-abstract cover (v0.7.0 render in `output/pdf/`) · open access.

---

Start with the [documentation index](docs/README.md). The separate
[defensive assurance note](docs/manuscript/README.md) links to a
[local trust-domain registry check](docs/verification/README.md) for readers who
want a bounded example of the evidence pipeline.

## What is in this repository

| Surface | What it holds |
| --- | --- |
| `manuscript/` | 18-section modular manuscript (17 numbered sections + references), 168-entry bibliography, 12 tables, 11 figures |
| `src/agentic_os_security/` | Pure evaluation layer: 24×9 stance matrix, 155-source evidence registry, threat model + authority ladder, 7 trust domains, 9 controls, 8-layer OS stack, mediation points, CIF concept map, 8 formal definitions |
| `skills/` | **Concepts as skills** — 9 harness-neutral SKILL.md definitions with a registry and conformance tests |
| `output/` | Retained generated figures, data, reports, and release render |
| `data/` | Claim ledger (86 sourced claims) |
| `tests/` | Zero-mock tests with a local coverage gate of `pytest --cov=src --cov-fail-under=90` |

## The evaluation at a glance

| Candidate class | Stance profile |
| --- | --- |
| Compartmentalized | 2 strong / 7 partial |
| Reproducible | 1 strong / 5 partial / 3 weak |
| Desktop | 7 strong / 34 partial / 22 weak |
| Server | 13 strong / 37 partial / 13 weak |
| Anonymity | 1 strong / 10 partial / 7 weak |
| High assurance | 4 strong / 14 partial / 3 weak / 6 not assessed |
| Mobile | 2 strong / 7 partial |
| Offensive toolkit | 8 partial / 10 weak |

## Concepts as skills

Every core concept of the review is available both as prose and as a **harness-neutral skill** — a machine-checkable SKILL.md with a registry entry and conformance tests, following the [CogSecSkills](https://github.com/docxology/CogSecSkills) doctrine (DOI [10.5281/zenodo.21520558](https://doi.org/10.5281/zenodo.21520558)):

`stance-evaluation` · `authority-ladder` · `trust-domain-design` · `delegation-bound` · `mediation-selection` · `incident-lessons` · `scenario-selection` · `configuration-invariants` · `defensive-stack`

Each skill names the manuscript section it operationalizes, the data artifact that regenerates it, and the test that pins it. Drop a skill into any agent harness to apply the review's vocabulary directly.

## Quickstart

Use Python 3.11 or newer. For a focused local check, follow the
[registry verification guide](docs/verification/README.md) in a disposable
worktree. Its findings concern the declared trust domains and control records.
The commands below are the broader published-review workflow.


```bash
uv sync --locked
uv run python scripts/00_preflight.py
uv run python scripts/10_evaluation_analysis.py      # evaluation matrix + 11 figures + validation
uv run python scripts/z_generate_manuscript_variables.py
uv run --locked --extra dev pytest tests/ --cov=src --cov-fail-under=90
```

Render the PDF from the [template repository](https://github.com/docxology/template) with this project linked under `projects/working/`.

## Repository map

```mermaid
flowchart LR
    A[skills/ concepts as skills] --> R[registry.yaml + conformance tests]
    S[src/ pure evaluation layer] --> A
    D[data/ claim ledger 86 claims] --> S
    M[manuscript/ 18 sections] --> P[render pipeline]
    S --> F[11 figures + 12 data artifacts]
    F --> M
```

## Claim boundaries

Assessments are **analytical judgments from documented designs, advisories, and incident reports** — not results of a comparative penetration test. No numeric security scores ("Qubes 9.4"-style) are assigned; stances are qualitative (`strong / partial / weak / not-assessed`). Vendor findings are labeled as vendor findings. The absence of a confirmed feature in this review is not proof that the feature is unavailable.

## Related works by the author

- [CogSecSkills: Multiharness Agentic Skills for Cognitive Security](https://doi.org/10.5281/zenodo.21520558) — the skills doctrine this repository follows
- [Cognitive Integrity Framework Part 1: Formal Foundations](https://doi.org/10.5281/zenodo.22134544) · [Part 2](https://doi.org/10.5281/zenodo.22134546) · [Part 3](https://doi.org/10.5281/zenodo.22134548)
- [AGEINT: Agentic Intelligence Curriculum](https://doi.org/10.5281/zenodo.20732274)

## License

MIT © 2026 Daniel Ari Friedman

<!-- docxology-public-standard -->
## Public-repository standard

This repository follows the docxology public-repository standard
([`docs/repository-standard.md`](docs/repository-standard.md)).

- **Documentation:** [`docs/README.md`](docs/README.md) · [`docs/documentation-index.md`](docs/documentation-index.md) · [`docs/verification.md`](docs/verification.md)
- **Guides:** [`docs/guides/getting-started.md`](docs/guides/getting-started.md) · [`docs/guides/testing.md`](docs/guides/testing.md) · [`docs/guides/manuscript-rendering.md`](docs/guides/manuscript-rendering.md) · [`docs/guides/versioning-and-releases.md`](docs/guides/versioning-and-releases.md)
- **Manuscript:** [`docs/manuscript/README.md`](docs/manuscript/README.md)
- **API reference:** [`docs/api/README.md`](docs/api/README.md)
- **Tests:** `uv run --no-sync pytest --cov=src --cov-fail-under=90 -q` (see [`tests/`](tests/) and the workflow definition under [`.github/workflows/`](.github/workflows/))
- **License:** see [`LICENSE`](LICENSE)
- **Citation:** see [`CITATION.cff`](CITATION.cff) and [`CHANGELOG.md`](CHANGELOG.md)

