# client/tests/test_error_handling.py
import pytest
from pathlib import Path
from client.src.storage.asset_store import AssetStore
from client.src.asset import Asset

class DummyUploader:
    def upload(self, asset): return True

class DummyState:
    def __init__(self): self.uploaded = set()
    def is_uploaded(self, h): return h in self.uploaded
    def mark_uploaded(self, h): self.uploaded.add(h)
    def save_state(self): pass

class DummyMetadata:
    def __init__(self): self.assets = []
    def exists(self, h): return False
    def add(self, a): self.assets.append(a)
    def save(self): pass

@pytest.fixture
def store():
    metadata = DummyMetadata()
    state = DummyState()
    uploader = DummyUploader()
    return AssetStore(metadata, state, uploader)

def test_file_not_exist(tmp_path, store):
    f = tmp_path / "nofile.txt"
    with pytest.raises(FileNotFoundError):
        Asset(f)

def test_permission_error(tmp_path, store, monkeypatch):
    f = tmp_path / "locked.txt"
    f.write_text("data")
    monkeypatch.setattr("builtins.open", lambda *a, **kw: (_ for _ in ()).throw(PermissionError()))
    store.process_file(f)
    # אין crash, המטאדאטה נשארת ריקה
    assert store.metadata.assets == []
