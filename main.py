from fastapi import FastAPI
from api.cake import cake_router as CakeRouter
from contextlib import asynccontextmanager
from db import initialize_database
from fastapi.middleware.cors import CORSMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    异步上下文管理器lifespan,用于在FastAPI应用启动和关闭时执行特定操作
    ·启动时打印"startup event"并初始化数据库
    关闭时打印"shutdown event"
    """
    print("startup event")
    await initialize_database()
    yield
    print("shutdown event")

app = FastAPI(lifespan=lifespan)
origins=[
    "http://localhost",
    "http://localhost:8080"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(CakeRouter, prefix="/cake")

