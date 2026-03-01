from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Index
from datetime import datetime
from app.core.database import Base


class Reservation(Base):
    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True, index=True)

    # Which question triggered this reservation
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)

    # Username who reserved
    username = Column(String, nullable=False)

    # Unique key (ex: msisdn)
    reserved_key = Column(String, nullable=False)

    # Timestamp
    created_at = Column(DateTime, default=datetime.utcnow)

    # Composite index for fast lookup
    __table_args__ = (
        Index("idx_question_reservedkey", "question_id", "reserved_key", unique=True),
    )