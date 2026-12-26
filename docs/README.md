# docs/

Project documentation for `agentic_os_security` — a standalone deep-review and
prospectus project on agentic security and operating systems (OpSec, cognitive
security, agentic cyber security).

## Start here

- [Defensive design assurance note](manuscript/README.md) — the maintained
  manuscript under `docs/manuscript/`, with its `Sections` list and render
  command.
- [Manuscript status](manuscript/MANUSCRIPT_STATUS.md) — repo type, revision,
  scope, evidence, and configured publication decision.
- [Local verification](verification/README.md) — the trust-domain registry replay,
  scoped tests, and pinned Template render.
- New here? Start with [quickstart.md](quickstart.md), then
  [architecture.md](architecture.md).
- Debugging a failed run? [troubleshooting.md](troubleshooting.md).

## Documentation map

| Document | Purpose |
| --- | --- |
| [`manuscript/README.md`](manuscript/README.md) | Maintained defensive assurance note: sections, render, and edition roles |
| [`manuscript/MANUSCRIPT_STATUS.md`](manuscript/MANUSCRIPT_STATUS.md) | Status and configured publication decision for the maintained note |
| [`manuscript/AGENTS.md`](manuscript/AGENTS.md) | Authoring contract for the note |
| [`verification/README.md`](verification/README.md) | Local registry check and pinned Template render/validation commands |
| [`quickstart.md`](quickstart.md) | Command entry points |
| [`architecture.md`](architecture.md) | Repository layers and module boundaries |
| [`agent_instructions.md`](agent_instructions.md) | Agent editing rules and verification |
| [`rendering_pipeline.md`](rendering_pipeline.md) | Manuscript-to-PDF/HTML render contract |
| [`output_conventions.md`](output_conventions.md) | `output/` naming and ownership |
| [`output_inventory.md`](output_inventory.md) | Generated figures, data artifacts, and their generators |
| [`syntax_guide.md`](syntax_guide.md) | Citations, cross-references, and token protocol |
| [`style_guide.md`](style_guide.md) | Prose and evidence style |
| [`testing_philosophy.md`](testing_philosophy.md) | Real-file, zero-mock testing contract |
| [`faq.md`](faq.md) | Common questions |
| [`forking_guide.md`](forking_guide.md) | Fork workflow |
| [`AGENTS.md`](AGENTS.md) | Documentation-tree editing rules |

## Manuscript editions

- `docs/manuscript/` is the maintained defensive design assurance note and the
  only manuscript source this documentation tree maintains.
- The root [`manuscript/`](../manuscript/) directory is the separate archived
  v0.7.0 publication source. It is retained unchanged with its published
  artifact links and is not maintained by this docs tree. See
  [`manuscript/README.md`](manuscript/README.md#editions-and-archive).
- `output/manuscript/` is generated render staging. Do not edit it.

Every file here describes **this** project. If you find references to the
template era's retired experiment tooling (numeric-optimization sweeps, live
status pages, staged performance runs), they are stale — remove them.

## Repository standard and navigation

- [documentation-index.md](documentation-index.md) — complete index of repository and standard documents
- [repository-standard.md](repository-standard.md) — docxology public-repository standard followed here
- [verification.md](verification.md) — reproducible verification commands and scope
- [guides/getting-started.md](guides/getting-started.md) · [guides/testing.md](guides/testing.md) · [guides/manuscript-rendering.md](guides/manuscript-rendering.md) · [guides/versioning-and-releases.md](guides/versioning-and-releases.md)
- [manuscript/README.md](manuscript/README.md) — manuscript sources and build/validation notes
- [api/README.md](api/README.md) — API reference index
