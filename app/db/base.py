"""
数据库模型基类模块。

所有 SQLAlchemy 数据模型都继承这里的 Base，
这样 SQLAlchemy 才能统一收集表结构，并在项目启动时自动建表。
"""

from sqlalchemy.orm import declarative_base

# 所有数据模型都要继承这个 Base，SQLAlchemy 通过它收集表结构信息
Base = declarative_base()
