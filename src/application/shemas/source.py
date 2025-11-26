from pydantic import BaseModel
from typing import List
from uuid import UUID


class SourceCreateDTO(BaseModel):
    name: str


class SourceWeightDTO(BaseModel):
    operator_id: int
    weight: int


class SourceWithWeightsCreateDTO(BaseModel):
    name: str
    weights: List[SourceWeightDTO]


class SourceResponseDTO(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True