
from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship

from src.infrastructure.sqlite.connection import Base

class OperatorWeight(Base):
    __tablename__ = 'operator_weights'

    id = Column(Integer, primary_key=True)
    operator_id = Column(Integer, ForeignKey('operators.id'), nullable=False)
    source_id = Column(Integer, ForeignKey('sources.id'), nullable=False)
    weight = Column(Integer, nullable=False, default=1)

    operator = relationship("Operator", back_populates="weights")
    source = relationship("Source", back_populates="weights")