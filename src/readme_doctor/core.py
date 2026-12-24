"""Core helpers for README Doctor."""
from pathlib import Path
import json


def read_text(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8")


def save_json(path: str | Path, value: object) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8")


def project_info() -> dict[str, str]:
    return {"name": "README Doctor", "features": "documentation checks, link scanning, section scoring, and report export"}
