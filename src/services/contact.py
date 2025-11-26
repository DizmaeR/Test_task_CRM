import random
from typing import Optional, List
from sqlalchemy.orm import Session

from src.application.shemas.contact import ContactResponseDTO
from src.infrastructure.sqlite.gateways.contact import ContactDBGateway
from src.infrastructure.sqlite.gateways.operator import OperatorDBGateway



class ContactService:
    def __init__(self, db: Session):
        self.db = db
        self.contact_gateway = ContactDBGateway(db)
        self.operator_gateway = OperatorDBGateway(db)

    def create_contact(
        self,
        lead_id: int,
        source_id: int,
        operator_id: Optional[int],
    ) -> ContactResponseDTO:
        return self.contact_gateway.create(lead_id, source_id, operator_id)

    def get_operator_load(self, operator_id: int) -> int:
        return self.contact_gateway.count_by_operator_id(operator_id)

    def list_contacts(self) -> List[ContactResponseDTO]:
        return self.contact_gateway.get_all()

    def select_operator_by_weights(
        self,
        eligible_operators_with_weights: List[tuple],
    ) -> Optional[int]:
        if not eligible_operators_with_weights:
            return None
        operators, weights = zip(*eligible_operators_with_weights)
        chosen = random.choices(operators, weights=weights)[0]
        return chosen.id