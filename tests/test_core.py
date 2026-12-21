import tempfile
from pathlib import Path

from suerichardsonnwar_kit.core import SuerichardsonnwarTool


def test_plan_empty_dir():
    with tempfile.TemporaryDirectory() as tmp:
        assert SuerichardsonnwarTool(tmp).plan() == []


def test_category_of_known_and_unknown():
    sorter = SuerichardsonnwarTool(".")
    assert sorter.category_of("a.png") == "images"
    assert sorter.category_of("a.unknown") == "other"


def test_apply_moves_files():
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "note.md").write_text("hi", encoding="utf-8")
        moved = SuerichardsonnwarTool(tmp).apply()
        assert moved == [("note.md", "docs")]
        assert Path(tmp, "docs", "note.md").is_file()
