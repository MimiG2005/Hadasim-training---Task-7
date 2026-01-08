from watchdog.events import FileSystemEventHandler
from pathlib import Path
from client.src.asset import Asset

import time
class Watcher(FileSystemEventHandler):
    def __init__(self, store):
        self.store = store
    def process_asset(self, path: Path):
        retries = 5
        for attempt in range(retries):
            try:
                asset = Asset(path)
                self.store.process_file(path)
                return
            except PermissionError:
                time.sleep(0.2)
        print(f"Skipping file after {retries} attempts: {path}")

    def on_created(self, event):
        if not event.is_directory:
            self.process_asset(Path(event.src_path))
    