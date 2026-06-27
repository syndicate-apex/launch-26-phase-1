from pydantic import BaseModel


class Tower(BaseModel):
    index: int

    x: float
    y: float