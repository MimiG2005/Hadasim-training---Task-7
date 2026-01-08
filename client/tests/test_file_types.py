# client/tests/test_file_types.py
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
    def exists(self, h): return any(a["hash"]==h for a in self.assets)
    def add(self, a): self.assets.append(a)
    def save(self): pass

@pytest.fixture
def store():
    metadata = DummyMetadata()
    state = DummyState()
    uploader = DummyUploader()
    return AssetStore(metadata, state, uploader)

@pytest.mark.parametrize("filename,content", [
    ("file.txt", "text content"),
    ("file.docx", "docx content"),
    ("image.png", "PNGDATA"),
    ("image.jpg", "JPGDATA"),
    ("document.pdf", "PDFDATA"),
])
def test_different_file_types(tmp_path, store, filename, content):
    f = tmp_path / filename
    f.write_text(content)
    store.process_file(f)
    assert store.metadata.assets[-1]["filename"] == filename
