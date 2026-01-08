# client/tests/test_asset.py
import pytest
from pathlib import Path
from client.src.asset import Asset
import hashlib

@pytest.fixture
def temp_file(tmp_path):
    f = tmp_path / "test.txt"
    f.write_text("hello world")
    return f

def test_calculate_hash(temp_file):
    asset = Asset(temp_file)
    expected_hash = hashlib.sha256(b"hello world").hexdigest()
    assert asset.hash == expected_hash

def test_to_metadata(temp_file):
    asset = Asset(temp_file)
    metadata = asset.to_metadata()
    assert metadata["hash"] == asset.hash
    assert metadata["filename"] == temp_file.name
    assert "uploaded_at" in metadata

def test_file_not_exist(tmp_path):
    f = tmp_path / "no_file.txt"
    with pytest.raises(FileNotFoundError):
        Asset(f)
