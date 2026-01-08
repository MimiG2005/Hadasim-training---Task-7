# client/src/state.py
import json
from pathlib import Path

class ClientState:
    def __init__(self, state_file: Path):
        self.state_file = state_file
        self.uploaded_hashes = set()
        self._load_state()  # שימו לב: private method

    def _load_state(self):
        """טוען את סטטוס ההעלאות מקובץ JSON"""
        if self.state_file.exists():
            try:
                with open(self.state_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.uploaded_hashes = set(data.get("uploaded_hashes", []))
            except (json.JSONDecodeError, FileNotFoundError):
                # אם הקובץ ריק או פגום – מתחילים עם סטייט ריק
                self.uploaded_hashes = set()
        else:
            self.uploaded_hashes = set()

    def save_state(self):
        """שומר את סטטוס ההעלאות"""
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.state_file, "w", encoding="utf-8") as f:
            json.dump({"uploaded_hashes": list(self.uploaded_hashes)}, f, indent=2)

    def is_uploaded(self, asset_hash: str) -> bool:
        return asset_hash in self.uploaded_hashes

    def mark_uploaded(self, asset_hash):
        if not asset_hash:
            return
        self.uploaded_hashes.add(asset_hash)
        self.save_state()
