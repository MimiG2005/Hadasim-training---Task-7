# client/tests/test_watcher.py
import pytest
from pathlib import Path
import time
from client.src.watcher import Watcher
from client.src.storage.asset_store import AssetStore
from client.src.asset import Asset

class DummyUploader:
    def upload(self, asset):
        return True

class DummyState:
    def __init__(self):
        self.uploaded = set()
    def is_uploaded(self, h): return h in self.uploaded
    def mark_uploaded(self, h): self.uploaded.add(h)
    def save_state(self): pass

class DummyMetadata:
    def __init__(self):
        self.assets = []
    def exists(self, h): return any(a["hash"]==h for a in self.assets)
    def add(self, a): self.assets.append(a)
    def save(self): pass

@pytest.fixture
def store(tmp_path):
    metadata = DummyMetadata()
    state = DummyState()
    uploader = DummyUploader()
    return AssetStore(metadata, state, uploader)

def test_watcher_add_file(tmp_path, store):
    f = tmp_path / "test.txt"
    f.write_text("hello")
    watcher = Watcher(store)
    watcher.process_asset(f)
    assert len(store.metadata.assets) == 1
    assert store.metadata.assets[0]["filename"] == "test.txt"

def test_watcher_permission_error(tmp_path, store, monkeypatch):
    f = tmp_path / "locked.txt"
    f.write_text("data")
    
    monkeypatch.setattr("builtins.open", lambda *a, **kw: (_ for _ in ()).throw(PermissionError()))
    watcher = Watcher(store)
    watcher.process_asset(f)
    # לא נזרק יוצא מהפונקציה
    assert len(store.metadata.assets) == 0
