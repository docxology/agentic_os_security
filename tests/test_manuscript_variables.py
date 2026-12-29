"""Manuscript variable generation: every token-plan key present as a string,
key-count contract, timestamp presence, JSON round-trip, and the
require_analysis_outputs gate.
"""

from __future__ import annotations

import hashlib
import json
import re

import pytest

from agentic_os_security import forecasts
from agentic_os_security import manuscript_variables
from agentic_os_security import registry

# Token-plan keys pinned in the brief.
CONFIG_TOKENS = [
    "CONFIG_VERSION",
    "CONFIG_REVIEW_DATE",
    "CONFIG_FORECAST_HORIZON",
    "CONFIG_NUM_CANDIDATES",
    "CONFIG_NUM_PROPERTIES",
    "CONFIG_NUM_SCENARIOS",
    "CONFIG_NUM_TRUST_DOMAINS",
    "CONFIG_NUM_CONTROLS",
    "CONFIG_NUM_INVARIANTS",
    "CONFIG_NUM_SOURCES",
    "CONFIG_KEYWORDS",
]
RESULT_TOKENS = [
    "RESULT_MATRIX_CELLS",
    "RESULT_MATRIX_COVERAGE_PCT",
    "RESULT_STANCE_STRONG_COUNT",
    "RESULT_STANCE_PARTIAL_COUNT",
    "RESULT_STANCE_WEAK_COUNT",
    "RESULT_STANCE_NA_COUNT",
    "RESULT_NUM_FIGURES",
    "RESULT_FORECAST_TOTAL",
    "RESULT_FORECAST_HIGH",
    "RESULT_FORECAST_MODERATE",
    "RESULT_FORECAST_LOW",
]
ARTIFACT_TOKENS = [
    "ARTIFACT_FIGURES",
    "ARTIFACT_DATA_FILES",
    "ARTIFACT_TOTAL",
]
ENVIRONMENT_TOKENS = [
    "GENERATION_TIMESTAMP",
    "PYTHON_VERSION",
    "NUMPY_VERSION",
    "PLATFORM",
    "CONFIG_HASH",
]

ALL_TOKENS = CONFIG_TOKENS + RESULT_TOKENS + ARTIFACT_TOKENS + ENVIRONMENT_TOKENS

EXPECTED_KEYWORDS = [
    "agentic security",
    "operating systems",
    "compartmentalization",
    "Qubes OS",
    "NixOS",
    "threat modeling",
    "cognitive security",
    "operational security",
    "agent orchestration",
    "offensive AI",
]


def test_generate_variables_returns_all_token_plan_keys_as_strings(tmp_project):
    variables = manuscript_variables.generate_variables(
        tmp_project, require_analysis_outputs=False
    )
    missing = [token for token in ALL_TOKENS if token not in variables]
    assert not missing, f"missing tokens: {missing}"
    for token in ALL_TOKENS:
        assert isinstance(variables[token], str), token
        assert variables[token] != "", token


def test_config_tokens_match_canonical_constants(tmp_project):
    variables = manuscript_variables.generate_variables(
        tmp_project, require_analysis_outputs=False
    )
    assert variables["CONFIG_VERSION"] == "0.7.0"
    assert variables["CONFIG_REVIEW_DATE"] == "2026-09-10"
    assert variables["CONFIG_FORECAST_HORIZON"] == "2028–2031"
    assert variables["CONFIG_NUM_CANDIDATES"] == "24"
    assert variables["CONFIG_NUM_PROPERTIES"] == "9"
    assert variables["CONFIG_NUM_SCENARIOS"] == "8"
    assert variables["CONFIG_NUM_TRUST_DOMAINS"] == "7"
    assert variables["CONFIG_NUM_CONTROLS"] == "9"
    assert variables["CONFIG_NUM_INVARIANTS"] == "9"
    assert variables["CONFIG_NUM_SOURCES"] == "155"
    for keyword in EXPECTED_KEYWORDS:
        assert keyword in variables["CONFIG_KEYWORDS"], keyword


def test_result_tokens_derived_from_registry_and_forecasts(tmp_project):
    variables = manuscript_variables.generate_variables(
        tmp_project, require_analysis_outputs=False
    )
    assert variables["RESULT_MATRIX_CELLS"] == "216"
    assert variables["RESULT_MATRIX_COVERAGE_PCT"] == "100.0"
    # Declared figure registry: 11 entries (v0.5.0 adds fig:incidents).
    assert variables["RESULT_NUM_FIGURES"] == str(
        len(manuscript_variables._declared_figure_files())
    )
    assert variables["RESULT_NUM_FIGURES"] == "11"

    stance_counts = registry.stance_counts()
    assert variables["RESULT_STANCE_STRONG_COUNT"] == str(stance_counts["strong"])
    assert variables["RESULT_STANCE_PARTIAL_COUNT"] == str(stance_counts["partial"])
    assert variables["RESULT_STANCE_WEAK_COUNT"] == str(stance_counts["weak"])
    assert variables["RESULT_STANCE_NA_COUNT"] == str(stance_counts["n_a"])

    forecast_counts = forecasts.counts_by_confidence()
    assert variables["RESULT_FORECAST_TOTAL"] == str(len(forecasts.FORECASTS))
    assert variables["RESULT_FORECAST_HIGH"] == str(forecast_counts["high"])
    assert variables["RESULT_FORECAST_MODERATE"] == str(forecast_counts["moderate"])
    assert variables["RESULT_FORECAST_LOW"] == str(forecast_counts["low"])


def test_generation_timestamp_present_and_config_hash_is_sha256(tmp_project):
    variables = manuscript_variables.generate_variables(
        tmp_project, require_analysis_outputs=False
    )
    assert variables["GENERATION_TIMESTAMP"].strip()
    assert variables["CONFIG_HASH"] == hashlib.sha256(
        (tmp_project / "manuscript" / "config.yaml").read_bytes()
    ).hexdigest()


def test_save_variables_round_trips_json(tmp_project):
    variables = manuscript_variables.generate_variables(
        tmp_project, require_analysis_outputs=False
    )
    target = tmp_project / "output" / "data" / "manuscript_variables.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    manuscript_variables.save_variables(variables, target)
    loaded = json.loads(target.read_text(encoding="utf-8"))
    assert loaded == variables


def test_require_analysis_outputs_raises_without_evaluation_matrix(tmp_project):
    with pytest.raises(Exception) as excinfo:
        manuscript_variables.generate_variables(
            tmp_project, require_analysis_outputs=True
        )
    message = str(excinfo.value).lower()
    assert "evaluation_matrix" in message or "output" in message


def test_require_analysis_outputs_satisfied_after_matrix_present(tmp_project):
    matrix = tmp_project / "output" / "data" / "evaluation_matrix.csv"
    matrix.parent.mkdir(parents=True, exist_ok=True)
    matrix.write_text(
        "candidate_id,candidate_name,property_id,stance\n", encoding="utf-8"
    )
    variables = manuscript_variables.generate_variables(
        tmp_project, require_analysis_outputs=True
    )
    assert variables["RESULT_MATRIX_CELLS"] == "216"


def test_artifact_tokens_are_stable_across_reruns_and_stray_files(tmp_project):
    matrix = tmp_project / "output" / "data" / "evaluation_matrix.csv"
    matrix.parent.mkdir(parents=True, exist_ok=True)
    matrix.write_text(
        "candidate_id,candidate_name,property_id,stance\n", encoding="utf-8"
    )
    first = manuscript_variables.generate_variables(tmp_project, require_analysis_outputs=True)
    target = tmp_project / "output" / "data" / "manuscript_variables.json"
    manuscript_variables.save_variables(first, target)
    (tmp_project / "output" / "data" / "stray.txt").write_text("not an artifact\n", encoding="utf-8")

    second = manuscript_variables.generate_variables(tmp_project, require_analysis_outputs=True)

    assert first == second
    assert first["ARTIFACT_DATA_FILES"] == str(
        len(manuscript_variables._declared_data_files())
    )
    assert first["ARTIFACT_FIGURES"] == str(
        len(manuscript_variables._declared_figure_files())
    )
    assert first["ARTIFACT_TOTAL"] == str(
        len(manuscript_variables._declared_data_files())
        + len(manuscript_variables._declared_figure_files())
    )


def test_resolved_figures_point_to_the_same_assets(project_root, tmp_project):
    resolved = tmp_project / "output/manuscript"
    resolved.mkdir()
    image = re.compile(r"^!\[.*?\]\(([^)]+)\)", re.MULTILINE)
    sources = {}
    for source in (project_root / "manuscript").glob("[0-9]*.md"):
        text = source.read_text(encoding="utf-8")
        if image.search(text):
            sources[source.name] = text
            (resolved / source.name).write_text(text, encoding="utf-8")
    assert sources

    manuscript_variables._rebase_resolved_figures(tmp_project)
    for name, original in sources.items():
        section = resolved / name
        text = section.read_text(encoding="utf-8")
        assert text == original.replace("](../output/figures/", "](../figures/")
        for target in image.findall(text):
            asset = (project_root / "output/manuscript" / target).resolve(strict=True)
            assert asset.parent == project_root / "output/figures"


def test_resolved_figure_rebasing_preserves_other_text_and_is_idempotent(tmp_project):
    directory = tmp_project / "output/manuscript"
    with pytest.raises(manuscript_variables.ManuscriptVariablesError, match="local resolved"):
        manuscript_variables._rebase_resolved_figures(tmp_project)
    directory.mkdir()
    section = directory / "01_intro.md"
    other = "[ordinary](../output/figures/data.csv)\n![external](https://example.org/x.png)\n"
    section.write_text(other + "![plot](../output/figures/plot.png){#fig:plot}\n")
    manuscript_variables._rebase_resolved_figures(tmp_project)
    manuscript_variables._rebase_resolved_figures(tmp_project)
    assert section.read_text() == other + "![plot](../figures/plot.png){#fig:plot}\n"


def test_hydration_never_modifies_a_linked_source(tmp_project):
    directory = tmp_project / "output/manuscript"
    directory.mkdir()
    source = tmp_project / "manuscript/01_intro.md"
    source.write_text("![plot](../output/figures/plot.png)\n")
    (directory / source.name).symlink_to(source)
    with pytest.raises(manuscript_variables.ManuscriptVariablesError, match="linked section"):
        manuscript_variables._rebase_resolved_figures(tmp_project)
    assert source.read_text() == "![plot](../output/figures/plot.png)\n"
