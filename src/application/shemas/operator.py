from pydantic import BaseModel
from typing import Optional



class OperatorCreateDTO(BaseModel):
    name: str
    is_active: bool = True
    max_leads: int = 10


class OperatorUpdateDTO(BaseModel):
    name: Optional[str] = None
    is_active: Optional[bool] = None
    max_leads: Optional[int] = None


class OperatorResponseDTO(BaseModel):
    id: int
    name: str
    is_active: bool
    max_leads: int

    class Config:
        from_attributes = True