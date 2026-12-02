"""
学生接口数据模型模块。

使用 Pydantic 定义请求参数和响应数据的格式，
FastAPI 会据此自动完成参数校验，并生成接口文档。
"""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class StudentCreate(BaseModel):
    """新增学生时的请求体。"""

    # ... 表示该字段必填；max_length=50 表示最长 50 个字符
    name: str = Field(..., max_length=50, description="学生姓名")

    # 不传 age 时默认使用 18
    age: int = Field(18, description="学生年龄")

    # 生日可以为空，日期格式为 YYYY-MM-DD，例如 2005-06-01
    birthday: date | None = Field(None, description="学生生日，格式：YYYY-MM-DD")


class StudentUpdate(BaseModel):
    """修改学生时的请求体。

    所有字段都是可选的，只传需要修改的字段即可。
    例如只传 {"age": 21}，就只会修改年龄，其他字段保持不变。
    """

    name: str | None = Field(None, max_length=50, description="学生姓名")
    age: int | None = Field(None, description="学生年龄")
    birthday: date | None = Field(None, description="学生生日，格式：YYYY-MM-DD")


class StudentOut(BaseModel):
    """返回给前端的学生数据格式。"""

    # from_attributes=True 允许直接把 SQLAlchemy 模型对象的属性转换成响应字段
    model_config = ConfigDict(from_attributes=True)

    id: int                    # 学生 id
    name: str                  # 学生姓名
    age: int                   # 学生年龄
    birthday: date | None      # 学生生日，可能为空
