from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from config.db_conf import get_db
from crud import news

router = APIRouter(prefix= "/api/news" , tags=["news"])

@router.get("/categories")
async def get_categories(skim:int = 0,limit:int=100,db:AsyncSession = Depends(get_db)):
    categories = await news.get_categories(db,skip=skim,limit=limit)
    return {
        "code":200,
        "msg": "获取新闻分类成功",
        "data":categories
    }


@router.get("/list")
async def get_news_list(
        category_id:int = Query(...,alias="categoryId"),
        page:int = 1,
        page_size:int = Query(...,alias="pageSize",len=100),
        db:AsyncSession = Depends(get_db),
):
    offset = (page - 1) * page_size
    news_list = await news.get_news_list(db,category_id,offset,page_size)
    total = await news.get_news_count(db,category_id)
    has_more = (offset + len(news_list)) < total
    return {
        "code":200,
        "massage":"获取新闻列表成功",
        "data": {
            "list":news_list,
            "total":total,
            "hasMore":has_more
        }
    }


@router.get("/detail")
async def get_news_detail(news_id:int = Query(...,alias="id"),db:AsyncSession = Depends(get_db)):
    news_detail = await news.get_news_detail(db,news_id)
    if not news_id:
        raise HTTPException(status_code=404,detail="查询新闻不存在")
    viwes_row = await news.increase_news_views(db,news_detail.id)
    if not viwes_row:
        raise HTTPException(status_code=404,detail="浏览次数更新失败")
    related_news = await news.get_news_related_list(db,news_detail.id,news_detail.category_id)

    return {
        "code":200,
        "message":"success",
        "data":{
            "id":news_detail.id,
            "title":news_detail.title,
            "content":news_detail.content,
            "image":news_detail.image,
            "author":news_detail.author,
            "publishTime":news_detail.publish_time,
            "categoryId":news_detail.category_id,
            "views":news_detail.views,
            "relatedNews":related_news
        }
    }






















