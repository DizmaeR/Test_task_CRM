from typing import Optional
from sqlalchemy.orm import Session

from src.application.shemas.lead import LeadResponseDTO, LeadCreateDTO
from src.infrastructure.sqlite.models.lead import Lead


class LeadDBGateway:
    def __init__(self, session: Session):
        self.session = session

    def get_by_external_id(self, external_id: str) -> Optional[LeadResponseDTO]:
        lead = self.session.query(Lead).filter(Lead.external_id == external_id).first()
        return LeadResponseDTO.model_validate(lead) if lead else None

    def create(self, dto: LeadCreateDTO) -> LeadResponseDTO:
        lead = Lead(external_id=dto.external_id)
        self.session.add(lead)
        self.session.commit()
        self.session.refresh(lead)
        return LeadResponseDTO.model_validate(lead)