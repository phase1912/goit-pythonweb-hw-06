from sqlalchemy import String
from sqlalchemy.orm import relationship, Mapped
from sqlalchemy.testing.schema import mapped_column

from app.domain.base import BaseModel


class Teacher(BaseModel):
    __tablename__ = 'teachers'

    name: Mapped[str] = mapped_column(String(100), nullable=False)

    subjects = relationship('Subject', back_populates='teacher')
