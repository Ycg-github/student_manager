"""
API 公共依赖模块。

集中存放接口通用的依赖函数，目前主要是数据库会话依赖。
"""

from sqlalchemy.orm import Session

from app.db.session import SessionLocal


def get_db():
    """
    FastAPI 数据库会话依赖。

    每次请求开始时创建一个数据库会话，请求结束后自动关闭，避免连接泄露。
    在接口函数中通过 db: Session = Depends(get_db) 使用。
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
