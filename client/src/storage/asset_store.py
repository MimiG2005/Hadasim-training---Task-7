from pathlib import Path
from client.src.storage.metadata import MetadataManager
from client.src.asset import Asset
from client.src.uploader import Uploader
from client.src.state import ClientState

class AssetStore:
    def __init__(self, metadata: MetadataManager, state: ClientState, uploader: Uploader):
        self.metadata = metadata
        self.state = state
        self.uploader = uploader

    def process_file(self, file_path: Path):
        # טיפול בקבצים שלא נגישים
        try:
            asset = Asset(file_path)
        except PermissionError:
            print(f"Permission denied for file: {file_path}, skipping...")
            return

        # אם המטאדאטה כבר קיימת – אין מה לעשות
        if self.metadata.exists(asset.hash):
            print(f"Already exists (metadata): {file_path}")
            return

        # אם הקובץ כבר הועלה – לא מעלים שוב, אבל מוסיפים מטאדטה
        if self.state.is_uploaded(asset.hash):
            print(f"Already uploaded (state), adding metadata: {file_path}")
            self.metadata.add(asset.to_metadata())
            self.metadata.save()
            return

        # העלאה רגילה
        if self.uploader.upload(asset):
            self.state.mark_uploaded(asset.hash)
            self.metadata.add(asset.to_metadata())
            self.state.save_state()
            self.metadata.save()
            print(f"Uploaded successfully: {file_path}")
        else:
            print(f"Upload failed: {file_path}")
            self.state.save_state()
            self.metadata.save()

    def exists(self, asset: Asset) -> bool:
        return self.metadata.exists(asset.hash)
