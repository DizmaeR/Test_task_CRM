from sqlite3 import IntegrityError
from typing import Optional, List
from sqlalchemy.orm import Session

from src.application.shemas.source import SourceResponseDTO, SourceCreateDTO
from src.infrastructure.sqlite.models.source import Source


class SourceDBGateway:
    def __init__(self, session: Session):
        self.session = session

    def get_by_name(self, name: str) -> Optional[SourceResponseDTO]:
        source = self.session.query(Source).filter(Source.name == name).first()
        return SourceResponseDTO.model_validate(source) if source else None


    def create(self, dto: SourceCreateDTO) -> SourceResponseDTO:
        try:
            source = Source(name=dto.name)
            self.session.add(source)
            self.session.commit()
            self.session.refresh(source)
            return SourceResponseDTO.model_validate(source)
        except IntegrityError:
            self.session.rollback()
            existing = self.get_by_name(dto.name)
            if existing is not None:
                return existing
            else:
                raise ValueError(f"Failed to create or retrieve source '{dto.name}'")

    def get_all(self) -> List[SourceResponseDTO]:
        sources = self.session.query(Source).all()
        return [SourceResponseDTO.model_validate(s) for s in sources]