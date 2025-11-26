from pydantic import BaseModel


class LeadCreateDTO(BaseModel):
    external_id: str


class LeadResponseDTO(BaseModel):
    id: int
    external_id: str

    class Config:
        from_attributes = True