"""Preflight script checks: Python floor, manuscript-config validation, and
exit codes. No mocks of the script's logic.
"""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

import yaml


def _load_preflight(project_root: Path):
    spec = importlib.util.spec_from_file_location(
        "preflight_script", project_root / "scripts" / "00_preflight.py"
    )
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_preflight_rejects_python_below_311(project_root, monkeypatch):
    preflight = _load_preflight(project_root)
    monkeypatch.setattr(sys, "version_info", (3, 10, 0))
    assert preflight.check_python_version() is False


def test_preflight_rejects_malformed_experiment_config(tmp_project, project_root, capsys):
    preflight = _load_preflight(project_root)
    config_path = tmp_project / "manuscript" / "config.yaml"
    loaded = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    loaded["experiment"]["candidate_ids"] = ["qubes_os", "nixos"]
    config_path.write_text(yaml.safe_dump(loaded, sort_keys=False), encoding="utf-8")

    assert preflight.check_experiment_config(tmp_project) is False
    captured = capsys.readouterr()
    assert "candidate_ids" in captured.out


def _malformed_checkout(project_root: Path, root: Path) -> Path:
    shutil.copytree(project_root / "src", root / "src")
    for directory in ("manuscript", "scripts", "tests", "data"):
        (root / directory).mkdir(parents=True, exist_ok=True)
    (root / "manuscript" / "references.bib").write_text("", encoding="utf-8")
    loaded = yaml.safe_load(
        (project_root / "manuscript" / "config.yaml").read_text(encoding="utf-8")
    )
    loaded["experiment"]["candidate_ids"] = ["qubes_os", "nixos"]
    (root / "manuscript" / "config.yaml").write_text(
        yaml.safe_dump(loaded, sort_keys=False), encoding="utf-8"
    )
    return root


def test_preflight_script_exits_one_for_malformed_checkout(tmp_path, project_root):
    checkout = _malformed_checkout(project_root, tmp_path / "checkout")
    result = subprocess.run(
        [
            sys.executable,
            str(project_root / "scripts" / "00_preflight.py"),
            "--project-root",
            str(checkout),
        ],
        cwd=checkout,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 1
    assert "candidate_ids" in result.stdout


def test_preflight_malformed_yaml_reports_failed_without_traceback(
    tmp_project, project_root, capsys
):
    preflight = _load_preflight(project_root)
    (tmp_project / "manuscript" / "config.yaml").write_text(
        "experiment: [unclosed\n", encoding="utf-8"
    )
    assert preflight.check_experiment_config(tmp_project) is False
    captured = capsys.readouterr()
    assert "experiment config: FAILED" in captured.out
    assert "Traceback" not in captured.out


def test_preflight_script_exits_one_for_malformed_yaml(tmp_path, project_root):
    checkout = _malformed_checkout(project_root, tmp_path / "checkout")
    (checkout / "manuscript" / "config.yaml").write_text(
        "experiment: [unclosed\n", encoding="utf-8"
    )
    result = subprocess.run(
        [
            sys.executable,
            str(project_root / "scripts" / "00_preflight.py"),
            "--project-root",
            str(checkout),
        ],
        cwd=checkout,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert result.returncode == 1
    assert "experiment config: FAILED" in result.stdout
    assert "Traceback" not in result.stderr