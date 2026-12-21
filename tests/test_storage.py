import json
from utils import storage


def test_save_and_load_data(tmp_path, monkeypatch):
    file = tmp_path / "database.json"
    monkeypatch.setattr(storage, "DATA_FILE", str(file))

    data = {"users": [], "projects": [], "tasks": []}

    storage.save_data(data)

    assert storage.load_data() == data


def test_load_missing_file(tmp_path, monkeypatch):
    file = tmp_path / "missing.json"
    monkeypatch.setattr(storage, "DATA_FILE", str(file))

    assert storage.load_data() == {
        "users": [],
        "projects": [],
        "tasks": []
    }


def test_load_invalid_json(tmp_path, monkeypatch):
    file = tmp_path / "database.json"
    file.write_text("invalid json")
    monkeypatch.setattr(storage, "DATA_FILE", str(file))

    assert storage.load_data() == {
        "users": [],
        "projects": [],
        "tasks": []
    }
