from pathlib import Path

from ai_email_assistant.knowledge import load_company_context


def test_load_company_context_reads_txt_and_md(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_text("Hello", encoding="utf-8")
    (tmp_path / "b.txt").write_text("World", encoding="utf-8")
    (tmp_path / "ignored.json").write_text("x", encoding="utf-8")

    content = load_company_context(str(tmp_path))

    assert "Hello" in content
    assert "World" in content
    assert "ignored" not in content
