from datetime import datetime

from pydantic import BaseModel


class SearchHistory(BaseModel):
    id: int
    user_id: int
    search_query: str
    search_time: datetime
