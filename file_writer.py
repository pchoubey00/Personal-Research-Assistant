from pathlib import Path
import json

def create_output_folder(topic: str) -> Path:
    safe_name = topic.lower().replace(" ", "_")
    folder = Path("output") / safe_name
    folder.mkdir(parents=True, exist_ok=True)
    return folder

def save_summary(folder: Path, content: str) -> str:
    file_path = folder / "summary.md"
    file_path.write_text(content, encoding="utf-8")
    return str(file_path)

def save_sources(folder: Path, sources: list[dict]) -> str:
    file_path = folder / "sources.json"
    file_path.write_text(json.dumps(sources, indent=2), encoding="utf-8")
    return str(file_path)