from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base


class QuestionOptionFlow(Base):
    __tablename__ = "question_option_flows"

    id = Column(Integer, primary_key=True, index=True)

    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)

    option_value = Column(String, nullable=False)

    next_question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)