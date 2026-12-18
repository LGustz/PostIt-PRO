import json
import os
from pathlib import Path
from PyQt6.QtCore import QStandardPaths

class Storage:
    def __init__(self):
        base = QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.AppDataLocation
        )
        self.directory = Path(base) / "PostItPro"
        self.directory.mkdir(parents=True, exist_ok=True)
        self.path = self.directory / "postits.json"

    def load(self):
        if not self.path.exists():
            return {"version": 1, "windows": []}
        try:
            with self.path.open("r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, dict) or not isinstance(data.get("windows"), list):
                raise ValueError("Estrutura de dados inválida")
            return data
        except (OSError, json.JSONDecodeError, ValueError):
            backup = self.path.with_suffix(".corrupted.json")
            try:
                os.replace(self.path, backup)
            except OSError:
                pass
            return {"version": 1, "windows": []}

    def save(self, data):
        temporary = self.path.with_suffix(".tmp")
        with temporary.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        temporary.replace(self.path)
