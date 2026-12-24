"""Claim ledger parity: schema, unique ids, artifact targets, and live values.

``data/claim_ledger.yaml`` is the single registry of numeric claims. This
test enforces its schema and re-derives every claim whose source is a
module constant, registry helper, or manuscript config expression.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

from agentic_os_security import (
    basis,
    evidence,
    forecasts,
    formal,
    orchestration,
    registry,
    stack,
    trust_domains,
)
from agentic_os_security.experiment_config import load_experiment_config

PROJECT_ROOT = Path(__file__).resolve().parents[1]
LEDGER_PATH = PROJECT_ROOT / "data" / "claim_ledger.yaml"

REQUIRED_FIELDS = {
    "claim_id",
    "kind",
    "value",
    "source",
    "source_tier",
    "freshness",
    "artifact_path",
}
ALLOWED_TIERS = {
    "project_source",
    "generated_metric",
    "manuscript_claim",
    "official_source",
}
ALLOWED_FRESHNESS = {"active"}


@pytest.fixture(scope="module")
def claims() -> list[dict]:
    data = yaml.safe_load(LEDGER_PATH.read_text(encoding="utf-8"))
    assert isinstance(data, dict) and isinstance(data.get("claims"), list)
    return data["claims"]


def _live_values() -> dict[str, object]:
    config = load_experiment_config(PROJECT_ROOT)
    matrix = registry.matrix_rows()
    coverage_pct = (
        100.0
        * sum(
            1
            for _, _, stance in matrix
            if stance in registry.STANCE_VOCAB
        )
        / len(matrix)
    )
    skills = yaml.safe_load(
        (PROJECT_ROOT / "skills" / "registry.yaml").read_text(encoding="utf-8")
    )["skills"]
    bib_text = (PROJECT_ROOT / "manuscript" / "references.bib").read_text(
        encoding="utf-8"
    )
    return {
        "review_date": config["review_date"],
        "forecast_horizon": config["forecast_horizon"],
        "matrix_stance_cells": len(matrix),
        "matrix_coverage_pct": coverage_pct,
        "num_candidates": len(registry.CANDIDATES),
        "num_properties": len(registry.PROPERTIES),
        "num_scenarios": len(registry.SCENARIOS),
        "num_trust_domains": len(trust_domains.TRUST_DOMAINS),
        "num_controls": len(trust_domains.CONTROLS),
        "num_configuration_invariants": len(
            trust_domains.CONFIGURATION_INVARIANTS
        ),
        "num_sources": len(evidence.SOURCES),
        "num_forecasts": len(forecasts.FORECASTS),
        "num_figures": len(config["figure_registry"]),
        "num_mitigation_classes": len(registry.MITIGATION_CLASSES),
        "defensive_stack_cells": len(registry.defensive_stack_rows()),
        "num_update_windows": len(registry.UPDATE_WINDOWS),
        "num_mediation_points": len(orchestration.MEDIATION_POINTS),
        "num_orchestration_patterns": len(
            orchestration.ORCHESTRATION_PATTERNS
        ),
        "stack-layers": len(stack.STACK_LAYERS),
        "formal-definitions": len(formal.FORMAL_DEFINITIONS),
        "stack-coverage-rows": len(stack.stack_rows()),
        "definition-blocks": len(formal.DEFINITION_BLOCKS),
        "lesson-taxonomy": len(evidence.LESSON_TAXONOMY),
        "candidate-basis-rows": len(basis.CANDIDATE_BASIS),
        "skills-count": len(skills),
        "bib-entry-count": len(
            re.findall(r"^@\w+\{", bib_text, re.MULTILINE)
        ),
        "references-section-number": 99,
    }


def test_claims_carry_required_fields(claims):
    for claim in claims:
        missing = REQUIRED_FIELDS - set(claim)
        assert not missing, (claim.get("claim_id"), missing)
        assert claim["kind"] == "number"
        assert claim["source_tier"] in ALLOWED_TIERS
        assert claim["freshness"] in ALLOWED_FRESHNESS


def test_claim_ids_are_unique(claims):
    ids = [claim["claim_id"] for claim in claims]
    assert len(ids) == len(set(ids))


def test_artifact_paths_exist(claims):
    for claim in claims:
        target = PROJECT_ROOT / claim["artifact_path"]
        assert target.is_file(), (claim["claim_id"], claim["artifact_path"])


def test_live_claims_match_their_registry_source(claims):
    by_id = {claim["claim_id"]: claim for claim in claims}
    for claim_id, expected in _live_values().items():
        assert claim_id in by_id, f"ledger is missing live claim {claim_id!r}"
        actual = by_id[claim_id]["value"]
        assert actual == expected, (claim_id, actual, expected)
