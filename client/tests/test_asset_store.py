# client/tests/test_asset_store.py
import tempfile
from pathlib import Path
import pytest
from client.src.asset import Asset
from client.src.storage.metadata import MetadataManager
from client.src.state import ClientState
from client.src.storage.asset_store import AssetStore

class FakeUploader:
    def upload(self, asset):
        return True  # תמיד מצליח

@pytest.fixture
def temp_dirs():
    with tempfile.TemporaryDirectory() as tmpdir:
        metadata_path = Path(tmpdir) / "metadata.json"
        state_path = Path(tmpdir) / "state.json"
        watch_dir = Path(tmpdir) / "watch"
        watch_dir.mkdir()
        yield metadata_path, state_path, watch_dir

def test_upload_txt_file(temp_dirs):
    metadata_path, state_path, watch_dir = temp_dirs

    metadata = MetadataManager(metadata_path)
    metadata.load()
    state = ClientState(state_path)
    uploader = FakeUploader()
    store = AssetStore(metadata, state, uploader)

    # יוצרים קובץ חדש
    file_path = watch_dir / "test.txt"
    file_path.write_text("Hello world!")

    store.process_file(file_path)

    # בדיקה שהמטאדאטה מעודכן
    all_assets = metadata.list_all()
    assert any(a["filename"] == "test.txt" for a in all_assets)

    # בדיקה שהסטייט מעודכן
    asset_hash = Asset(file_path).hash
    assert state.is_uploaded(asset_hash)
