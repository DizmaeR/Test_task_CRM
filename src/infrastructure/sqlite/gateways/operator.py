from typing import Optional, List
from sqlalchemy.orm import Session

from src.application.shemas.operator import OperatorResponseDTO, OperatorCreateDTO, OperatorUpdateDTO
from src.infrastructure.sqlite.models.operator import Operator


class OperatorDBGateway:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, operator_id: int) -> Optional[OperatorResponseDTO]:
        op = self.session.query(Operator).filter(Operator.id == operator_id).first()
        return OperatorResponseDTO.model_validate(op) if op else None

    def create(self, dto: OperatorCreateDTO) -> OperatorResponseDTO:
        op = Operator(
            name=dto.name,
            is_active=dto.is_active,
            max_leads=dto.max_leads,
        )
        self.session.add(op)
        self.session.commit()
        self.session.refresh(op)
        return OperatorResponseDTO.model_validate(op)

    def update(self, operator_id: int, dto: OperatorUpdateDTO) -> OperatorResponseDTO:
        op = self.session.query(Operator).filter(Operator.id == operator_id).first()
        if not op:
            raise ValueError("Operator not found")

        if dto.name is not None:
            op.name = dto.name
        if dto.is_active is not None:
            op.is_active = dto.is_active
        if dto.max_leads is not None:
            op.max_leads = dto.max_leads

        self.session.commit()
        self.session.refresh(op)
        return OperatorResponseDTO.model_validate(op)

    def get_all(self) -> List[OperatorResponseDTO]:
        operators = self.session.query(Operator).all()
        return [OperatorResponseDTO.model_validate(o) for o in operators]