from datetime import datetime

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime

from db import Base


class SearchHistoryDB(Base):
    __tablename__ = "search_history"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    search_query = Column(String, nullable=False)
    search_time = Column(DateTime, default=datetime.now)
