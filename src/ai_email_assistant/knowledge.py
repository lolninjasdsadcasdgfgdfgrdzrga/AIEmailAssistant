from pathlib import Path


def load_company_context(context_dir: str = "company_context") -> str:
    """Load all text/markdown context files into one string."""
    path = Path(context_dir)
    if not path.exists():
        return ""

    chunks: list[str] = []
    for file_path in sorted(path.glob("**/*")):
        if file_path.is_file() and file_path.suffix.lower() in {".txt", ".md"}:
            chunks.append(f"## Source: {file_path.name}\n{file_path.read_text(encoding='utf-8')}")
    return "\n\n".join(chunks)
