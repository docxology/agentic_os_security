"""Release identity: the package ``__version__`` agrees with every release
metadata file (pyproject, CITATION.cff, manuscript/config.yaml)."""

from __future__ import annotations

import tomllib
from pathlib import Path

import yaml

from agentic_os_security import __version__


def test_package_version_matches_pyproject(project_root):
    data = tomllib.loads((project_root / "pyproject.toml").read_text(encoding="utf-8"))
    assert __version__ == data["project"]["version"]


def test_package_version_matches_citation_cff(project_root):
    data = yaml.safe_load((project_root / "CITATION.cff").read_text(encoding="utf-8"))
    assert __version__ == str(data["version"])


def test_package_version_matches_manuscript_config(project_root):
    data = yaml.safe_load(
        (project_root / "manuscript" / "config.yaml").read_text(encoding="utf-8")
    )
    assert __version__ == data["paper"]["version"]
