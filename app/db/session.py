"""
数据库连接模块。

负责创建数据库引擎和数据库会话工厂。
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import DATABASE_URL

# 创建数据库引擎（内部维护连接池）
# pool_pre_ping=True：每次从连接池取连接前先检查连接是否可用，避免 MySQL 断开后报错
# pool_recycle=3600：连接使用超过 1 小时后自动回收，防止 MySQL 主动断开空闲连接
# connect_args：传给 PyMySQL 的连接参数，connect_timeout=10 表示连接超时时间为 10 秒
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
    connect_args={"connect_timeout": 10},
)

# 创建数据库会话工厂
# autocommit=False：需要手动调用 commit() 提交事务
# autoflush=False：查询前不自动刷新待写入的数据，避免执行意外的 SQL
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
