from pathlib import Path


def test_db_folder_exists(project_root: Path):
    db_dir = project_root / "db"
    assert db_dir.exists()
    assert db_dir.is_dir()