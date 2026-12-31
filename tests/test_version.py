"""Separate development metadata from the published review."""

from __future__ import annotations

import json
import tomllib

import yaml

from agentic_os_security import __version__


def test_package_version_matches_pyproject(project_root):
    data = tomllib.loads((project_root / "pyproject.toml").read_text(encoding="utf-8"))
    assert __version__ == data["project"]["version"]


def test_package_version_matches_citation_cff(project_root):
    data = yaml.safe_load((project_root / "CITATION.cff").read_text(encoding="utf-8"))
    assert __version__ == str(data["version"])


def test_package_version_matches_maintained_note(project_root):
    data = yaml.safe_load((project_root / "docs/manuscript/config.yaml").read_bytes())
    assert data["paper"]["version"] == __version__
    assert data["publication"]["intended_version"] == __version__
    assert data["publication"]["release_status"] == "unreleased"
    assert not data["publication"].get("doi")
    for filename in ("codemeta.json", ".zenodo.json"):
        record = json.loads((project_root / filename).read_bytes())
        assert record["version"] == __version__
        assert "doi" not in record and "identifier" not in record


def test_archived_review_keeps_published_identity(project_root):
    source = yaml.safe_load((project_root / "manuscript/config.yaml").read_bytes())
    citation = yaml.safe_load((project_root / "CITATION.cff").read_bytes())
    assert "doi" not in citation and "date-released" not in citation
    archive = project_root / "docs/releases/v0.7.0"
    original = yaml.safe_load((archive / "CITATION.cff").read_bytes())
    report = json.loads((archive / "zenodo-report.json").read_bytes())
    metadata = json.loads((archive / "codemeta.json").read_bytes())
    preferred = citation["preferred-citation"]
    for field in ("authors", "version", "title", "doi", "date-released"):
        assert preferred[field] == original[field]
    assert preferred["doi"] == source["publication"]["doi"] == "10.5281/zenodo.22754352"
    assert report["doi"] == metadata["identifier"] == preferred["doi"]
    assert preferred["version"] == source["paper"]["version"] == "0.7.0"
    assert report["version"] == metadata["version"] == preferred["version"]
