# models/universe.py

from pydantic import BaseModel
from typing import List

from models.planet import Planet


class UniverseMetadata(BaseModel):
    system_name: str

    speed_of_light_kms: float
    max_void_hop_distance_km: float
    coordinate_scale_unit_km: float

    tower_processing_delay_ms: float
    fiber_speed_fraction: float


class Universe(BaseModel):
    universe_metadata: UniverseMetadata
    nodes: List[Planet]