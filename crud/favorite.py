from sqlalchemy import select, delete, func
from sqlalchemy.ext.asyncio import AsyncSession

from models.favorite import Favorite
from models.news import News


async def is_new_favorite(
        db: AsyncSession,
        user_id: int,
        news_id: int,
):
    query = select(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    result = await db.execute(query)
    return result.scalar_one_or_none() is not None   #返回布尔值



async def add_new_favorite(
        db: AsyncSession,
        user_id: int,
        news_id: int,
):
        favorite = Favorite(news_id=news_id, user_id=user_id)
        db.add(favorite)
        await db.commit()
        await db.refresh(favorite)
        return favorite

async def remove_news_favorite(
        news_id: int,
        user_id: int,
        db: AsyncSession,
):
    stmt = delete(Favorite).where(Favorite.news_id == news_id, Favorite.user_id == user_id)
    result = await db.execute(stmt)
    await db.commit()
    return result.rowcount > 0


async def get_favorites_list(
        db: AsyncSession,
        user_id: int,
        page: int = 1,
        page_size: int = 10,
):
        count_query = select(func.count()).where(Favorite.user_id == user_id)
        count_result = await db.execute(count_query)
        total = count_result.scalar_one_or_none()

        offset = (page - 1) * page_size
        query = (select(News,Favorite.created_at.label("Favorite_time"),Favorite.id.label("Favorite_id"))
                 .join(Favorite,Favorite.news_id == News.id)
                 .where(Favorite.user_id == user_id)
                 .order_by(Favorite.created_at.desc())
                 .offset(offset)
                 .limit(page_size)
                 )
        result = await db.execute(query)
        rows = result.all()
        return rows,total


async def remove_all_favorite(
        db: AsyncSession,
        user_id: int,
):
    stmt = delete(Favorite).where(Favorite.user_id == user_id)
    result = await db.execute(stmt)
    await db.commit()
    return result.rowcount or 0

















