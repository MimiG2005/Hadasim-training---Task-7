# asset.py

from pathlib import Path
import hashlib
import datetime

class Asset:
    def __init__(self, path: Path):
        self.path = path
        self.hash = self.calculate_hash()
        self.last_modified = path.stat().st_mtime

    def calculate_hash(self) -> str:
        if not self.path.exists():
            raise FileNotFoundError(self.path)
        """חשב hash של הקובץ (SHA256) כדי למנוע העלאה כפולה"""
        sha256 = hashlib.sha256()
        with open(self.path, "rb") as f:
            while chunk := f.read(8192):
                sha256.update(chunk)
        return sha256.hexdigest()
    def to_metadata(self):
        return {
        "hash": self.hash,
        "filename": self.path.name,
        "uploaded_at": datetime.datetime.now().isoformat()

    }
