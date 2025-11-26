from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from src.infrastructure.sqlite.connection import Base


class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    external_id = Column(String, unique=True, index=True)

    contacts = relationship("Contact", back_populates="lead", cascade="all, delete-orphan")
