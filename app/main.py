"""
项目入口模块。

负责创建 FastAPI 应用、注册路由，并在项目启动时自动创建数据表。
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import models  # noqa: F401  导入模型，确保建表时能读取到表结构
from app.api.router import api_router
from app.db.base import Base
from app.db.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理。

    yield 之前的代码在项目启动时执行，yield 之后的代码在项目关闭时执行。
    这里在启动时调用 create_all()：表不存在就创建，表已存在则跳过。
    """
    Base.metadata.create_all(bind=engine)
    yield


# 创建 FastAPI 应用
# title、description、version 会显示在自动生成的接口文档中
app = FastAPI(
    title="学生管理系统",
    description="使用 FastAPI + MySQL 实现 student 表的增删改查",
    version="1.0.0",
    lifespan=lifespan,
)

# 注册 API 总路由，学生接口的最终路径仍然是 /students
app.include_router(api_router)


@app.get("/health", tags=["系统"], summary="健康检查")
def health():
    """健康检查接口。

    供监控程序、IDE 或部署平台探测服务是否存活。
    服务正常时返回 200 和 {"status": "ok"}。
    """
    return {"status": "ok"}


@app.get("/", tags=["首页"], summary="项目首页")
def index():
    """访问根路径时返回提示信息，也可以用来检查服务是否启动成功。"""
    return {"message": "学生管理系统运行中，接口文档地址：/docs"}
