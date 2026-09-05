from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.status import HTTP_404_NOT_FOUND

from config.db_conf import get_db
from crud import history
from crud.history import add_history
from models.users import User
from schemas.history import HistoryAddRequest, HistoryListResponse
from utils.Response import success_response
from utils.auth import get_current_user

router = APIRouter(prefix="/api/history",tags=["history"])


@router.post("/add")
async def add_user_history(
        data: HistoryAddRequest,
        user: User = Depends(get_current_user),
        db:AsyncSession = Depends(get_db)
):
    history = await add_history(user.id, data.news_id,db)
    return success_response(message="添加成功", data=history)

@router.get("/list")
async def get_history_list(
        db: AsyncSession = Depends(get_db),
        user: User = Depends(get_current_user),
        page: int =Query(1,ge=1),
        page_size: int =Query(100,ge=1,le=100,alias="pageSize")
):
    rows,total = await history.get_history_list(user.id,db,page,page_size)
    history_list = [{
        **news.__dict__,
        "history_id":history_id,
        "view_time":view_time
    }for news,view_time,history_id in rows]
    has_more = total > page_size * page
    return success_response(message="获取浏览列表成功", data=HistoryListResponse(list=history_list,total=total,hasMore=has_more))


@router.delete("/delete/{history_id}")
async def delete_user_history(
        history_id: int,
        db: AsyncSession = Depends(get_db),
        user: User = Depends(get_current_user),
):
    result = await history.remove_news_history(user.id,db,history_id)
    if not result:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="删除失败")
    return success_response(message="删除成功")


@router.delete("/clear")
async def clear_history(
        db: AsyncSession = Depends(get_db),
        user: User = Depends(get_current_user),
):
    result = await history.clear_history_list(db,user.id)
    return success_response(message=f"清空了{result}条浏览记录")


