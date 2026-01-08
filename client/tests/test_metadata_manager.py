# client/tests/test_metadata_manager.py

import json
import pytest
from pathlib import Path
from client.src.storage.metadata import MetadataManager

@pytest.fixture
def tmp_metadata_file(tmp_path):
    """מחזיר Path לקובץ JSON זמני"""
    return tmp_path / "metadata.json"

def test_load_empty_file(tmp_metadata_file):
    # יוצרים קובץ ריק
    tmp_metadata_file.write_text("")
    manager = MetadataManager(tmp_metadata_file)
    manager.load()
    assert manager.list_all() == []

def test_add_and_exists(tmp_metadata_file):
    manager = MetadataManager(tmp_metadata_file)
    manager.load()
    
    asset = {"hash": "abc123", "filename": "file.txt", "uploaded_at": "2026-01-07T10:00:00"}
    
    # קודם לא קיים
    assert not manager.exists("abc123")
    
    # מוסיפים
    manager.add(asset)
    assert manager.exists("abc123")
    assert manager.list_all() == [asset]

def test_save_and_load(tmp_metadata_file):
    manager = MetadataManager(tmp_metadata_file)
    asset1 = {"hash": "hash1", "filename": "file1.txt", "uploaded_at": "2026-01-07T10:00:00"}
    asset2 = {"hash": "hash2", "filename": "file2.txt", "uploaded_at": "2026-01-07T10:00:00"}
    
    manager.add(asset1)
    manager.add(asset2)
    manager.save()
    
    # טוענים מחדש
    new_manager = MetadataManager(tmp_metadata_file)
    new_manager.load()
    assert new_manager.list_all() == [asset1, asset2]
