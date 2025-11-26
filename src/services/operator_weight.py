from typing import List
from sqlalchemy.orm import Session
from src.infrastructure.sqlite.gateways.operator_weight import OperatorWeightDBGateway


class OperatorWeightService:
    def __init__(self, db: Session):
        self.gateway = OperatorWeightDBGateway(db)

    def set_weights_for_source(self, source_id: int, weights_data: List[dict]) -> None:
        self.gateway.set_weights_for_source(source_id, weights_data)

    def get_weights_for_source(self, source_id: int):
        return self.gateway.get_by_source_id(source_id)