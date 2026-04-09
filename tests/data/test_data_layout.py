from pathlib import Path


def test_data_folder_exists(project_root: Path):
    data_dir = project_root / "data"
    assert data_dir.exists()
    assert data_dir.is_dir()