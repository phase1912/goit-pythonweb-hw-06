from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship, Mapped
from sqlalchemy.testing.schema import mapped_column

from app.domain.base import BaseModel


class Group(BaseModel):
    __tablename__ = 'groups'

    name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)

    students = relationship('Student', back_populates='group')
