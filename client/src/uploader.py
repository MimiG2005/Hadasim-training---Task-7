
import requests

class Uploader:
    def __init__(self, server_url: str):
        self.server_url = server_url

    def upload(self, asset) -> bool:
        with open(asset.path, "rb") as f:
            files = {"file": (asset.path.name, f)}
            try:
                response = requests.post(
                self.server_url,
                files=files,
                timeout=5)
                if response.status_code == 200 and response.json().get("success"):
                    return True
            except Exception as e:
                print(f"Upload failed: {e}")
        return False
