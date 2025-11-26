from typing import List
from sqlalchemy.orm import Session

from src.application.shemas.source import SourceCreateDTO, SourceResponseDTO
from src.infrastructure.sqlite.gateways.source import SourceDBGateway



class SourceService:
    def __init__(self, db: Session):
        self.gateway = SourceDBGateway(db)

    def create_source(self, dto: SourceCreateDTO) -> SourceResponseDTO:
        return self.gateway.create(dto)

    def list_sources(self) -> List[SourceResponseDTO]:
        return self.gateway.get_all()

    def get_source_by_name(self, name: str) -> SourceResponseDTO | None:
        return self.gateway.get_by_name(name)