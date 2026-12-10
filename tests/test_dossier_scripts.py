from __future__ import annotations

from pathlib import Path

import export_db_to_dossiers
import import_dossiers_to_db
import validate_frontmatter
from models import Base, Camp
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def test_parse_dossier_guards_yaml_boolean_on_region(tmp_path: Path) -> None:
    dossier = tmp_path / "ontario-sample.md"
    dossier.write_text(
        "---\n"
        "record_id: ca-on-sample\n"
        "name: Sample Ontario Camp\n"
        "country: CA\n"
        "region: ON\n"
        "city: Kingston\n"
        "---\n\n"
        "# Sample Ontario Camp\n",
        encoding="utf-8",
    )

    parsed = import_dossiers_to_db.parse_dossier(dossier)
    assert parsed is not None
    assert parsed["region"] == "ON"


def test_validate_frontmatter_requires_closing_delimiter_newline() -> None:
    missing_newline = "---\nrecord_id: x\nname: X\n---"
    valid = "---\nrecord_id: x\nname: X\n---\n\n# X\n"

    assert validate_frontmatter.extract_frontmatter(missing_newline) is None
    assert validate_frontmatter.extract_frontmatter(valid) == {"record_id": "x", "name": "X"}


def test_export_dossiers_curated_only_filters_public_records(tmp_path: Path, monkeypatch) -> None:
    db_path = tmp_path / "test.db"
    db_url = f"sqlite:///{db_path}"
    engine = create_engine(db_url)
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    db = Session()

    db.add_all(
        [
            Camp(record_id="r-draft", name="Draft Camp", country="US", region="TX", city="Austin", venue_name="V1", draft_status="draft", is_excluded=False),
            Camp(record_id="r-cand", name="Candidate Camp", country="US", region="TX", city="Austin", venue_name="V2", draft_status="candidate", is_excluded=None),
            Camp(record_id="r-pending", name="Pending Camp", country="US", region="TX", city="Austin", venue_name="V3", draft_status="candidate_pending", is_excluded=False),
            Camp(record_id="r-excl", name="Excluded Camp", country="US", region="TX", city="Austin", venue_name="V4", draft_status="draft", is_excluded=True),
            Camp(record_id="r-multi", name="Multi Venue", country="US", region="TX", city="Austin", venue_name="V5", draft_status="multi_venue", is_excluded=False),
        ]
    )
    db.commit()
    db.close()

    camps_dir = tmp_path / "camps"
    camps_dir.mkdir()
    monkeypatch.setattr(export_db_to_dossiers, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(export_db_to_dossiers, "CAMPS_DIR", camps_dir)

    counts = export_db_to_dossiers.export_dossiers(
        db_url=db_url,
        country_filter=None,
        region_filter=None,
        dry_run=False,
        curated_only=True,
    )

    assert counts["created"] == 2
    exported_names = {p.name for p in camps_dir.rglob("*.md")}
    assert any("r-draft" in name for name in exported_names)
    assert any("r-cand" in name for name in exported_names)
    assert not any("r-pending" in name or "r-excl" in name or "r-multi" in name for name in exported_names)
