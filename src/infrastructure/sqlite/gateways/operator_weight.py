from typing import List
from sqlalchemy.orm import Session
from src.infrastructure.sqlite.models.operator_weight import OperatorWeight


class OperatorWeightDBGateway:
    def __init__(self, session: Session):
        self.session = session

    def get_by_source_id(self, source_id: int) -> List[OperatorWeight]:
        return (
            self.session.query(OperatorWeight)
            .filter(OperatorWeight.source_id == source_id)
            .all()
        )

    def set_weights_for_source(self, source_id: int, weights_data: List[dict]):
        self.session.query(OperatorWeight).filter(
            OperatorWeight.source_id == source_id
        ).delete()

        # Добавляем новые
        for item in weights_data:
            weight = OperatorWeight(
                source_id=source_id,
                operator_id=item["operator_id"],
                weight=item["weight"],
            )
            self.session.add(weight)

        self.session.commit()