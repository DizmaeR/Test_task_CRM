from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime


class ContactCreateDTO(BaseModel):
    external_id: str
    source_name: str


class ContactResponseDTO(BaseModel):
    id: int
    lead_id: int
    source_id: int
    operator_id: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True