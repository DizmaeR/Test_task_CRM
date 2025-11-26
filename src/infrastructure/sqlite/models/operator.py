
from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from src.infrastructure.sqlite.connection import Base
class Operator(Base):
    __tablename__ = 'operators'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    max_leads = Column(Integer, default=10)

    weights = relationship("OperatorWeight", back_populates="operator")
    contacts = relationship("Contact", back_populates="operator")
