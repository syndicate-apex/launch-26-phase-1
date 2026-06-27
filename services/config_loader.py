# services/config_loader.py

import json
from pathlib import Path

from models.universe import Universe

class ConfigLoader:
    def __init__(self, config_path: str):
        self.config_path = Path(config_path)

    def load(self) -> Universe:
        """
        Load and return the universe configuration.
        """
        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Configuration file not found: {self.config_path}"
            )

        with open(self.config_path, "r", encoding="utf-8") as file:
            raw_data = json.load(file)
        
        universe = Universe(**raw_data)

        return universe