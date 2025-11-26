
from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from src.infrastructure.sqlite.connection import Base
class Source(Base):
    __tablename__ = 'sources'
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

    contacts = relationship("Contact", back_populates="source")
    weights = relationship("OperatorWeight", back_populates="source")