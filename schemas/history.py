from datetime import datetime
from typing import Optional
from pydantic import Field, BaseModel, ConfigDict

from models.base import NewsItemBase


class HistoryAddRequest(BaseModel):
     news_id: int = Field(...,alias= "newsId")


class HistoryListRequest(NewsItemBase):
    history_id: int = Field(...,alias= "historyId")
    view_time: Optional[datetime] = Field(alias="viewTime")

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )


class HistoryListResponse(BaseModel):
    list:list[HistoryListRequest]
    total: int
    has_more: bool = Field(alias="hasMore")

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
