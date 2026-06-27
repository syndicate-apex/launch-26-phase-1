from pydantic import BaseModel, Field
from typing import List, Dict, Any


class Packet(BaseModel):

    origin_id: str

    destination_id: str

    current_id: str

    payload: str

    hop_log: List[Dict[str, Any]] = Field(
        default_factory=list
    )