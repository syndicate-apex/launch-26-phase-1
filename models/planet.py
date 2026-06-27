# models/planet.py

from pydantic import BaseModel, Field


class Planet(BaseModel):
    id: str
    codex: int = Field(gt=1)

    x: float
    y: float

    radius_km: float = Field(gt=0)

    active_towers: int = Field(ge=4)

    atmosphere_thickness_km: float = Field(ge=0)

    refraction_index: float = Field(gt=0)