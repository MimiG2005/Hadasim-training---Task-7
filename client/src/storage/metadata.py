from pathlib import Path
import json

class MetadataManager:
    def __init__(self, metadata_path: Path):
        self.metadata_path = metadata_path
        self.assets = []
        if not self.metadata_path.exists():
        # אם הקובץ לא קיים – צור אותו עם רשימה ריקה
            self.metadata_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.metadata_path, "w", encoding="utf-8") as f:
                json.dump([], f)


    def exists(self, asset_hash: str) -> bool:
        """
        בודק אם קיים נכס עם hash נתון במטא־דאטה
        """
        for asset in self.assets:
            if asset.get("hash") == asset_hash:
                return True
        return False
    
    def load(self):
        if self.metadata_path.exists():
            try:
                with open(self.metadata_path, "r", encoding="utf-8") as f:
                    self.assets = json.load(f)
            except json.JSONDecodeError:
                # אם הקובץ ריק או לא תקין – מתחילים עם רשימה ריקה
                self.assets = []
        else:
            # אם הקובץ לא קיים – רשימה ריקה
            self.assets = []

    def add(self, asset_metadata: dict):
        """
         מוסיף asset חדש לרשימה בזיכרון
        """
        self.assets.append(asset_metadata)


    def save(self):
        """
         שומר את self.assets חזרה ל־JSON על הדיסק
        """
        self.metadata_path.parent.mkdir(parents=True, exist_ok=True)  # מוודא שהתיקייה קיימת
        with open(self.metadata_path, "w", encoding="utf-8") as f:
            json.dump(self.assets, f, ensure_ascii=False, indent=2)

    def list_all(self):
        """
        מחזיר את כל הדאטה 
        """
        return self.assets





    


