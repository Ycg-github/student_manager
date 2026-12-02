"""
学生接口路由模块。

定义 student 表的增删改查接口，所有接口统一使用 /students 前缀。
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.crud import student as student_crud
from app.schemas.student import StudentCreate, StudentOut, StudentUpdate

# prefix：该路由下所有接口的路径前缀
# tags：接口文档中的分组名称
router = APIRouter(prefix="/students", tags=["学生管理"])


@router.post("", response_model=StudentOut, status_code=201, summary="新增学生")
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    """新增学生。

    - student：请求体，FastAPI 会自动校验字段格式
    - db：通过 Depends(get_db) 注入数据库会话，请求结束后自动关闭
    - 新增成功返回学生数据，状态码为 201
    """
    return student_crud.create_student(db, student)


@router.get("", response_model=list[StudentOut], summary="查询学生列表")
def list_students(db: Session = Depends(get_db)):
    """查询所有学生，返回学生列表。"""
    return student_crud.get_students(db)


@router.get("/{student_id}", response_model=StudentOut, summary="根据id查询学生")
def get_student(student_id: int, db: Session = Depends(get_db)):
    """根据 id 查询学生，学生不存在时返回 404。"""
    db_student = student_crud.get_student(db, student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="学生不存在")
    return db_student


@router.put("/{student_id}", response_model=StudentOut, summary="修改学生信息")
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db),
):
    """修改学生信息。

    只传需要修改的字段即可；学生不存在时返回 404。
    """
    db_student = student_crud.get_student(db, student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="学生不存在")
    return student_crud.update_student(db, db_student, student)


@router.delete("/{student_id}", summary="删除学生")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    """根据 id 删除学生，学生不存在时返回 404。"""
    db_student = student_crud.get_student(db, student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="学生不存在")
    student_crud.delete_student(db, db_student)
    return {"message": "删除成功"}
