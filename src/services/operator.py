from typing import List
from sqlalchemy.orm import Session

from src.application.shemas.operator import OperatorCreateDTO, OperatorResponseDTO, OperatorUpdateDTO
from src.infrastructure.sqlite.gateways.operator import OperatorDBGateway


class OperatorService:
    def __init__(self, db: Session):
        self.gateway = OperatorDBGateway(db)

    def create_operator(self, dto: OperatorCreateDTO) -> OperatorResponseDTO:
        return self.gateway.create(dto)

    def list_operators( self ) -> List[OperatorResponseDTO]:
        return self.gateway.get_all()

    def update_operator(self, operator_id: int, dto: OperatorUpdateDTO) -> OperatorResponseDTO:
        return self.gateway.update(operator_id, dto)