from sqlalchemy.orm import Session

from src.application.shemas.lead import LeadResponseDTO, LeadCreateDTO
from src.infrastructure.sqlite.gateways.lead import LeadDBGateway


class LeadService:
    def __init__(self, db: Session):
        self.gateway = LeadDBGateway(db)

    def get_or_create_lead(self, external_id: str) -> LeadResponseDTO:
        lead = self.gateway.get_by_external_id(external_id)
        if not lead:
            lead = self.gateway.create(LeadCreateDTO(external_id=external_id))
        return lead

    def list_leads(self):
        from src.infrastructure.sqlite.models.lead import Lead
        return self.gateway.session.query(Lead).all()