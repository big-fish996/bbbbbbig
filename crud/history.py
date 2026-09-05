from datetime import datetime

from sqlalchemy import select, func, delete
from sqlalchemy.ext.asyncio import AsyncSession

from models.favorite import Favorite
from models.history import History
from models.news import News


async def add_history(
        user_id: int,
        news_id: int,
        db: AsyncSession
):
    stmt = select(History).where(History.user_id == user_id, History.news_id == news_id)
    result = await db.execute(stmt)
    history = result.scalar_one_or_none()
    if history is None:
        history = History(news_id=news_id, user_id=user_id)
        db.add(history)
    else:
        history.view_time = datetime.now()

    await db.commit()
    await db.refresh(history)
    return history


async def get_history_list(
        user_id: int,
        db: AsyncSession,
        page: int,
        page_size: int,
):
    count_query = select(func.count()).where(History.user_id == user_id)
    count_result = await db.execute(count_query)
    total = count_result.scalar_one_or_none()
    offset = (page - 1) * page_size
    stmt = (select(News,History.view_time,History.id.label("history_id"))
            .join(History,News.id == History.news_id)
            .where(History.user_id == user_id)
            .order_by(History.view_time.desc())
            .offset(offset)
            .limit(page_size))
    result = await db.execute(stmt)
    rows = result.all()
    return rows,total


async def remove_news_history(
        user_id: int,
        db: AsyncSession,
        history_id: int,
):
    query = delete(History).where(History.user_id == user_id, History.news_id == history_id)
    result = await db.execute(query)
    await db.commit()
    return result.rowcount > 0

async def clear_history_list(db,user_id:int):
    query = delete(History).where(History.user_id == user_id)
    result = await db.execute(query)
    await db.commit()
    return result.rowcount

