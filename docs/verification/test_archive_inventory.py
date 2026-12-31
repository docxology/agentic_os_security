"""Guard the two distinct PDF records without touching any release output."""

import hashlib
import json

import pytest

from archive_inventory import MANIFEST, PDF, ROOT, git, inventory, verify_table


def test_inventory_binds_both_pdf_records() -> None:
    facts = inventory()
    revision = facts["commit"]
    pdf = git("show", f"{revision}:{PDF}")
    (entry,) = (
        row
        for row in json.loads(git("show", f"{revision}:{MANIFEST}"))["entries"]
        if row["path"] == PDF
    )
    assert facts["tracked_pdf"]["size_bytes"] == len(pdf)
    assert facts["tracked_pdf"]["sha256"] == hashlib.sha256(pdf).hexdigest()
    assert facts["historical_manifest"]["size_bytes"] == entry["size_bytes"]
    assert facts["historical_manifest"]["sha256"] == entry["sha256"]
    readme = (ROOT / "docs/manuscript/README.md").read_text(encoding="utf-8")
    verify_table(facts, readme)
    for key in ("tracked_pdf", "historical_manifest"):
        row = facts[key]
        for field in (row["sha256"], f"{row['size_bytes']:,}"):
            with pytest.raises(ValueError, match=key):
                verify_table(facts, readme.replace(field, "different"))


def test_duplicate_receipt_row_is_rejected() -> None:
    facts = inventory()
    readme = (ROOT / "docs/manuscript/README.md").read_text(encoding="utf-8")
    with pytest.raises(ValueError, match="tracked_pdf"):
        verify_table(facts, readme + "\n" + readme)
