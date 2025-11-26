from sqlalchemy.orm import Session

from src.services.contact import ContactService
from src.services.lead import LeadService
from src.services.operator_weight import OperatorWeightService
from src.services.source import SourceService


class DistributionService:
    def __init__(self, db: Session):
        self.db = db
        self.lead_service = LeadService(db)
        self.source_service = SourceService(db)
        self.weight_service = OperatorWeightService(db)
        self.contact_service = ContactService(db)

    def register_contact(self, external_id: str, source_name: str):
        # 1. Лид
        lead = self.lead_service.get_or_create_lead(external_id)

        # 2. Источник
        source = self.source_service.get_source_by_name(source_name)
        if not source:
            raise ValueError(f"Source '{source_name}' not found")

        # 3. Веса
        weights = self.weight_service.get_weights_for_source(source.id)

        # 4. Отбор операторов
        eligible = []
        for w in weights:
            op = self.contact_service.operator_gateway.get_by_id(w.operator_id)
            if not op or not op.is_active:
                continue
            current_load = self.contact_service.get_operator_load(op.id)
            if current_load < op.max_leads:
                eligible.append((op, w.weight))

        # 5. Выбор
        operator_id = self.contact_service.select_operator_by_weights(eligible)

        # 6. Создание
        return self.contact_service.create_contact(lead.id, source.id, operator_id)