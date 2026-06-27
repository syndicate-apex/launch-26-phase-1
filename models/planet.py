from pydantic import BaseModel, Field
from typing import List

from models.tower import Tower

class Planet(BaseModel):
    id: str
    codex: int = Field(gt=1)

    x: float
    y: float

    radius_km: float = Field(gt=0)

    active_towers: int = Field(ge=4)

    atmosphere_thickness_km: float = Field(ge=0)

    refraction_index: float = Field(gt=0)

    towers: List[Tower] = []

def get_tower(self, index: int):
    return self.towers[index]    