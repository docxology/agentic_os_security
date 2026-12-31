# Versioning and releases

The Python package and the [maintained assurance note](../manuscript/README.md)
share the planned version `2026.12.31`. Use `YYYY.MM.DD` for development and
append a numeric revision for additional versions on the same day. Keep the
package, lockfile, API index, citation and planned changelog entry in sync.
Record the commit when discussing an unreleased build.

The [published review](https://doi.org/10.5281/zenodo.22754352) remains at
`0.7.0`. Its [source](../../manuscript/config.yaml) and [release notes](../releases/v0.7.0.md)
describe the publication. The earlier [citation](../releases/v0.7.0/CITATION.cff),
[CodeMeta record](../releases/v0.7.0/codemeta.json) and
[Zenodo metadata](../releases/v0.7.0/zenodo-report.json) are preserved byte for
byte from revision `4e42baff`. The root citation recommends that review.

Run the [verification checks](../verification.md) before a release. Create a
tag or deposit only with maintainer authorization. Preserve existing tags and
minted DOIs.
