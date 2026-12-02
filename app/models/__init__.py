"""
数据模型包。

在这里统一导入所有模型，确保导入 app.models 时，
所有表都会注册到 Base.metadata 中，启动时才能自动建表。
"""

from app.models.student import Student

__all__ = ["Student"]
