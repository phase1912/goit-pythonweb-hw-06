from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import relationship, Mapped
from sqlalchemy.testing.schema import mapped_column

from app.domain.base import BaseModel


class Subject(BaseModel):
    __tablename__ = 'subjects'

    name: Mapped[str] = mapped_column(String(100), nullable=False)
    teacher_id: Mapped[int] = mapped_column(Integer, ForeignKey('teachers.id'), nullable=False)

    teacher = relationship('Teacher', back_populates='subjects')
    grades = relationship('Grade', back_populates='subject')
