# client/tests/test_client_state.py
import json
from pathlib import Path
import tempfile
import pytest
from client.src.state import ClientState

@pytest.fixture
def temp_state_file():
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir) / "state.json"

def test_create_new_state(temp_state_file):
    state = ClientState(temp_state_file)
    # סטייט ריק
    assert state.uploaded_hashes == set()
    # עכשיו שומרים את הסטייט – הקובץ נוצר
    state.save_state()
    assert temp_state_file.exists()

def test_mark_and_check_uploaded(temp_state_file):
    state = ClientState(temp_state_file)
    state.mark_uploaded("abc123")
    assert state.is_uploaded("abc123") is True
    assert state.is_uploaded("does_not_exist") is False

def test_persistence(temp_state_file):
    state = ClientState(temp_state_file)
    state.mark_uploaded("hash1")
    state.mark_uploaded("hash2")
    
    # טוענים מחדש מהקובץ
    new_state = ClientState(temp_state_file)
    assert new_state.is_uploaded("hash1") is True
    assert new_state.is_uploaded("hash2") is True
    assert new_state.is_uploaded("hash3") is False

def test_empty_file(temp_state_file):
    # יוצרים קובץ ריק ידנית
    temp_state_file.write_text("")
    state = ClientState(temp_state_file)
    # צריך להתחיל עם סט ריק
    assert state.uploaded_hashes == set()
