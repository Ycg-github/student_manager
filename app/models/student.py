"""
学生数据模型模块。

使用 SQLAlchemy 定义 student 表的结构，字段与给定的建表语句保持一致。
"""

from sqlalchemy import Column, Date, Integer, String

from app.db.base import Base


class Student(Base):
    """学生表模型，对应数据库中的 student 表。"""

    __tablename__ = "student"  # 数据库中真实的表名

    # 主键 id：整数类型，自增，由数据库自动生成
    id = Column(Integer, primary_key=True, autoincrement=True, comment="主键id")

    # 学生姓名：字符串类型，最大长度 50，不能为空
    name = Column(String(50), nullable=False, comment="学生姓名")

    # 学生年龄：整数类型，不能为空
    # default=18 是 Python 层的默认值；server_default="18" 是数据库层的默认值 DEFAULT 18
    age = Column(Integer, nullable=False, default=18, server_default="18", comment="学生年龄")

    # 学生生日：日期类型，允许为空
    birthday = Column(Date, nullable=True, comment="学生生日")
