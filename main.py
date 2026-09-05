from fastapi import FastAPI
from routers import news, users, favorite, history
from fastapi.middleware.cors import CORSMiddleware

from utils.exception_handlers import register_exception_handlers

app = FastAPI()

@app.get("/")
def index():
    return {"msg": "FastAPI 启动成功！"}


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     #允许的源
    allow_credentials=True,  #允许携带cookie
    allow_methods=["*"],     #允许的请求方法
    allow_headers=["*"],     #允许的请求头
)

#注册异常处理器
register_exception_handlers(app)
app.include_router(news.router)
app.include_router(users.router)
app.include_router(favorite.router)
app.include_router(history.router)
