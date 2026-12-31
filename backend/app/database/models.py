from sqlalchemy import Column, Float, Integer, String, Text
from .database import Base

class Submission(Base):
    __tablename__ = "submissions"
    id = Column(Integer, primary_key=True)
    cleaned_text = Column(Text)
    predicted_label = Column(String)
    confidence_score = Column(Float)
