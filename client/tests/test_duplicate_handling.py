# client/tests/test_duplicate_handling.py
import pytest
from pathlib import Path
from client.src.storage.asset_store import AssetStore

class DummyUploader:
    def upload(self, asset): return True

class DummyState:
    def __init__(self): self.uploaded = set()
    def is_uploaded(self, h): return h in self.uploaded
    def mark_uploaded(self, h): self.uploaded.add(h)
    def save_state(self): pass

class DummyMetadata:
    def __init__(self): self.assets = []
    def exists(self, h): return any(a["hash"]==h for a in self.assets)
    def add(self, a): self.assets.append(a)
    def save(self): pass

@pytest.fixture
def store():
    metadata = DummyMetadata()
    state = DummyState()
    uploader = DummyUploader()
    return AssetStore(metadata, state, uploader)

def test_duplicate_file(tmp_path, store):
    f1 = tmp_path / "dup.txt"
    f1.write_text("same content")
    f2 = tmp_path / "dup.txt"
    f2.write_text("same content")

    # ראשונה
    store.process_file(f1)
    # שניה – צריכה לזהות כפילות על פי hash
    store.process_file(f2)
    
    assert len(store.metadata.assets) == 1
