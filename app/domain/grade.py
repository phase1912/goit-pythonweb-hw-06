from datetime import datetime
from sqlalchemy import Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from app.domain.base import BaseModel


class Grade(BaseModel):
    __tablename__ = 'grades'

    student_id: Mapped[int] = mapped_column(Integer, ForeignKey('students.id'), nullable=False)
    subject_id: Mapped[int] = mapped_column(Integer, ForeignKey('subjects.id'), nullable=False)
    grade: Mapped[float] = mapped_column(Float, nullable=False)
    date_received: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=False)

    student = relationship('Student', back_populates='grades')
    subject = relationship('Subject', back_populates='grades')
