from typing import Optional, List
from sqlalchemy.orm import Session

from src.application.shemas.contact import ContactResponseDTO
from src.infrastructure.sqlite.models.contact import Contact


class ContactDBGateway:
    def __init__(self, session: Session):
        self.session = session

    def create(
        self,
        lead_id: int,
        source_id: int,
        operator_id: Optional[int],
    ) -> ContactResponseDTO:
        contact = Contact(
            lead_id=lead_id,
            source_id=source_id,
            operator_id=operator_id,
        )
        self.session.add(contact)
        self.session.commit()
        self.session.refresh(contact)
        return ContactResponseDTO.model_validate(contact)

    def count_by_operator_id(self, operator_id: int) -> int:
        return self.session.query(Contact).filter(Contact.operator_id == operator_id).count()

    def get_by_lead_id(self, lead_id: int) -> List[ContactResponseDTO]:
        contacts = self.session.query(Contact).filter(Contact.lead_id == lead_id).all()
        return [ContactResponseDTO.model_validate(c) for c in contacts]

    def get_all(self) -> List[ContactResponseDTO]:
        contacts = self.session.query(Contact).all()
        return [ContactResponseDTO.model_validate(c) for c in contacts]