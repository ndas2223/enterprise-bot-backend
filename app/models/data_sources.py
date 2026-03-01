from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from app.core.database import Base


class DataSource(Base):
    __tablename__ = "data_sources"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    type = Column(String, nullable=False)  # excel, oracle
    file_path = Column(String, nullable=False)
    active = Column(Boolean, default=True)

    questions = relationship("Question", back_populates="data_source")