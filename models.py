from sqlalchemy import Column, Integer, String
from database import Base

class Bookmark(Base):
    __tablename__ = "bookmarks"

    id       = Column(Integer, primary_key=True, index=True)
    title    = Column(String, nullable=False)
    url      = Column(String, nullable=False)
    category = Column(String, index=True, default="General")
    
