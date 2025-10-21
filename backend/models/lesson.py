from sqlalchemy import Column, Integer, String, Text
from .database import Base

class Lesson(Base):
    __tablename__ = "lessons"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    function_name = Column(String(50), nullable=False)
    theory = Column(Text, nullable=False)
    complexity = Column(String(50), nullable=False)
    implementation_steps = Column(Text, nullable=False)
