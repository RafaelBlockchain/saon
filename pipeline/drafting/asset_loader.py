from pathlib import Path
from typing import List

from .config import CLAUSES_DIR, PARTIALS_DIR


def load_text_asset(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8").strip()


def load_clause(category: str, filename: str) -> str:
    return load_text_asset(CLAUSES_DIR / category / filename)


def load_partial(category: str, filename: str) -> str:
    return load_text_asset(PARTIALS_DIR / category / filename)


def load_multiple_clauses(category: str, filenames: List[str]) -> List[str]:
    return [load_clause(category, name) for name in filenames if load_clause(category, name)]


def load_multiple_partials(category: str, filenames: List[str]) -> List[str]:
    return [load_partial(category, name) for name in filenames if load_partial(category, name)]