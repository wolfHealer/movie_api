from fastapi import FastAPI
from contextlib import asynccontextmanager
from db import initialize_database
from fastapi.middleware.cors import CORSMiddleware
from api import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    异步上下文管理器lifespan,用于在FastAPI应用启动和关闭时执行特定操作
    ·启动时打印"startup event"并初始化数据库
    关闭时打印"shutdown event"
    """
    print("startup event")
    # 初始化数据库连接
    await initialize_database()
    yield
    print("shutdown event")

app = FastAPI(lifespan=lifespan,
              # docs_url=None,
              # redoc_url=None,
              # openapi_url=None
              )

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to zhonghua world."}

app.include_router(router, prefix="/v1")

