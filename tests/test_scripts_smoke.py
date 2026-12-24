"""Script smoke checks: 00_preflight.py runs under the project interpreter
and exits 0. Subprocess only — no mocks of the script's logic.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.slow


def test_preflight_exits_zero(project_root):
    result = subprocess.run(
        [sys.executable, str(project_root / "scripts" / "00_preflight.py")],
        cwd=project_root,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, (
        f"preflight failed (exit {result.returncode})\n"
        f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    )


def test_project_pythonpath_is_src_layout(project_root):
    # The preflight script imports from src/; confirm the layout it expects.
    assert (project_root / "src" / "agentic_os_security" / "__init__.py").exists()


def _clean_env() -> dict[str, str]:
    env = dict(os.environ)
    env.pop("TEMPLATE_REPO_ROOT", None)
    return env


def test_variables_script_template_mode_missing_injector_exits_one(tmp_path, project_root):
    template = tmp_path / "template"
    (template / "infrastructure").mkdir(parents=True)
    (template / "pyproject.toml").write_text("[project]\nname = 'template'\n", encoding="utf-8")
    project = template / "projects" / "agentic_os_security"
    (project / "manuscript").mkdir(parents=True)
    shutil.copyfile(
        project_root / "manuscript" / "config.yaml",
        project / "manuscript" / "config.yaml",
    )
    result = subprocess.run(
        [
            sys.executable,
            str(project_root / "scripts" / "z_generate_manuscript_variables.py"),
            "--project-root",
            str(project),
            "--allow-draft",
        ],
        cwd=project,
        capture_output=True,
        text=True,
        timeout=120,
        env=_clean_env(),
    )
    assert result.returncode == 1, result.stderr
    assert "infrastructure" in result.stderr


def test_variables_script_standalone_mode_exits_zero(tmp_path, project_root):
    project = tmp_path / "standalone"
    (project / "manuscript").mkdir(parents=True)
    shutil.copyfile(
        project_root / "manuscript" / "config.yaml",
        project / "manuscript" / "config.yaml",
    )
    matrix = project / "output" / "data" / "evaluation_matrix.csv"
    matrix.parent.mkdir(parents=True)
    matrix.write_text("candidate_id,candidate_name,property_id,stance\n", encoding="utf-8")
    result = subprocess.run(
        [
            sys.executable,
            str(project_root / "scripts" / "z_generate_manuscript_variables.py"),
            "--project-root",
            str(project),
        ],
        cwd=project,
        capture_output=True,
        text=True,
        timeout=120,
        env=_clean_env(),
    )
    assert result.returncode == 0, result.stderr
