
import argparse
import time
from pathlib import Path
from watchdog.observers import Observer

from client.src.watcher import Watcher
from client.src.asset import Asset
from client.src.state import ClientState
from client.src.uploader import Uploader
from client.src.storage.asset_store import AssetStore
from client.src.storage.metadata import MetadataManager

def main():
    parser = argparse.ArgumentParser(description="Asset Catalog Client")
    parser.add_argument("--watch", required=True, help="Directory to watch")
    args = parser.parse_args()

    watch_dir = Path(args.watch)
    if not watch_dir.exists():
        print(f"Directory does not exist: {watch_dir}")
        return

    print("Client started")
    print(f"Watching directory: {watch_dir}")

    # נתיבים לפי קונבנציה של לינוקס (XDG)
    metadata_path = Path.home() / ".local" / "share" / "asset_catalog_metadata.json"
    state_path = Path.home() / ".local" / "share" / "asset_catalog_state.json"

    metadata = MetadataManager(metadata_path)
    metadata.load()  # טוענים את המטאדטה הקיימת
    state = ClientState(state_path)
    uploader = Uploader("http://localhost:8000/upload")
    store = AssetStore(metadata, state, uploader)

    observer = Observer()
    observer.schedule(Watcher(store), str(watch_dir), recursive=False)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping client...")
        observer.stop()
    observer.join()

if __name__ == "__main__":
    main()
