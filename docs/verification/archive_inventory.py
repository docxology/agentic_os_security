"""Check the assurance README's two local PDF records against one Git revision."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PDF = "output/pdf/agentic_os_security_combined.pdf"
MANIFEST = "output/reports/artifact_manifest.json"


def git(*args: str) -> bytes:
    return subprocess.check_output(
        ["git", "--no-replace-objects", *args], cwd=ROOT, timeout=30
    )


def inventory() -> dict:
    # WHY: the sparse build omits the archived output and reuses its filenames.
    # Bind both records to the same immutable commit before generating the note.
    revision = git("rev-parse", "HEAD").decode().strip()
    pdf_blob = git("rev-parse", f"{revision}:{PDF}").decode().strip()
    manifest_blob = git("rev-parse", f"{revision}:{MANIFEST}").decode().strip()
    payload = git("cat-file", "blob", pdf_blob)
    catalog = git("cat-file", "blob", manifest_blob)
    (row,) = (item for item in json.loads(catalog)["entries"] if item["path"] == PDF)
    if row["contract_match"] is not True:
        raise ValueError("The historical manifest did not accept the PDF")
    return {
        "commit": revision,
        "tracked_pdf": {
            "path": PDF,
            "git_blob": pdf_blob,
            "size_bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
        },
        "historical_manifest": {
            "path": MANIFEST,
            "git_blob": manifest_blob,
            "file_sha256": hashlib.sha256(catalog).hexdigest(),
            "pdf_path": row["path"],
            "size_bytes": row["size_bytes"],
            "sha256": row["sha256"],
        },
        "scope": "Local Git records only. This check does not verify the remote deposit or ZIP.",
    }


def verify_table(facts: dict, readme: str) -> None:
    labels = {
        "tracked_pdf": "Standalone deposited and tracked PDF",
        "historical_manifest": "PDF inside the deposited ZIP",
    }
    for key, label in labels.items():
        record = facts[key]
        line = f"| {label} | {record['size_bytes']:,} | `{record['sha256']}` |"
        if readme.splitlines().count(line) != 1:
            raise ValueError(f"{key} differs from the assurance README")


def main() -> None:
    facts = inventory()
    verify_table(facts, (ROOT / "docs/manuscript/README.md").read_text(encoding="utf-8"))
    target = ROOT / "output/data/archive_file_inventory.json"
    if (ROOT / "manuscript").exists() or target.parent.resolve() != target.parent:
        raise ValueError("Use the isolated sparse worktree in docs/verification/README.md")
    with target.open("x", encoding="utf-8") as stream:
        json.dump(facts, stream, indent=2)
        stream.write("\n")


if __name__ == "__main__":
    main()
