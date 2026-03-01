from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base


class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)

    module_id = Column(Integer, ForeignKey("modules.id"), nullable=False)
    question_text = Column(String, nullable=False)

    data_source_id = Column(Integer, ForeignKey("data_sources.id"), nullable=False)

    sheet_name = Column(String)
    filter_logic = Column(String)
    columns_json = Column(String)  # store JSON string
    reserve_flag = Column(Boolean, default=True)
    active = Column(Boolean, default=True)
    is_root = Column(Boolean, default=False)
    question_type = Column(String)
    options_json = Column(String, nullable=True)

    module = relationship("Module", back_populates="questions")
    data_source = relationship("DataSource", back_populates="questions")

    from sqlalchemy.orm import relationship

flows = relationship(
    "QuestionOptionFlow",
    foreign_keys="QuestionOptionFlow.question_id",
    cascade="all, delete"
)