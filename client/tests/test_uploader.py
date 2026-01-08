# client/tests/test_uploader.py
import pytest
from client.src.uploader import Uploader
from pathlib import Path

class DummyAsset:
    def __init__(self, path):
        self.path = path

def test_upload_fail(tmp_path, monkeypatch):
    f = tmp_path / "file.txt"
    f.write_text("dummy")
    asset = DummyAsset(f)
    uploader = Uploader("http://localhost:1234/upload")

    # מונקפאטש ל־requests.post כדי לכפות כישלון
    import requests
    def dummy_post(*args, **kwargs):
        class Resp:
            status_code = 500
            def json(self): return {"success": False}
        return Resp()
    monkeypatch.setattr(requests, "post", dummy_post)
    assert not uploader.upload(asset)
