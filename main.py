from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from contextlib import asynccontextmanager
from config.config import initiate_database, close_database

from routes import front_router as FrontRouter, back_router as BackRouter



@asynccontextmanager
async def lifespan(app: FastAPI):
    print("项目启动....")
    # 数据库连接初始化
    await initiate_database()
    yield

    # 数据库连接关闭
    await close_database()
    print("数据库连接已关闭")
    print("项目已关闭")



app = FastAPI(
    lifespan=lifespan,
    # docs_url= None,
    # redoc_url= None,
    # openapi_url= None
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


current_file_path = os.path.abspath(__file__)
# 获取当前文件所在目录
current_dir = os.path.dirname(current_file_path)
# 根据项目目录，向上移动到项目根目录
root_dir = os.path.join(current_dir, "public")
# 挂载静态文件目录
app.mount("/static",StaticFiles(directory=root_dir),name="static")



@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to movie-api."}


app.include_router(FrontRouter, prefix="/api")
app.include_router(BackRouter, prefix="/back_api")
