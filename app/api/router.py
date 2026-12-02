"""
API 路由汇总模块。

在这里统一注册各个业务模块的路由，
以后新增业务模块时，只需要新增路由文件并在这里 include_router。
"""

from fastapi import APIRouter

from app.api.routes import student

# 创建 API 总路由
# 如果以后需要接口版本管理，可以把这里改成 APIRouter(prefix="/api/v1")
api_router = APIRouter()

# 注册学生管理路由
api_router.include_router(student.router)
