"""
学生数据库操作模块。

把增删改查的数据库操作集中放在这里，
路由函数只负责接收请求和返回结果，代码结构更清晰。
"""

from sqlalchemy.orm import Session

from app.models.student import Student
from app.schemas.student import StudentCreate, StudentUpdate


def get_students(db: Session):
    """查询所有学生，并按 id 升序排列。"""
    return db.query(Student).order_by(Student.id).all()


def get_student(db: Session, student_id: int):
    """根据 id 查询学生，找不到时返回 None。"""
    return db.query(Student).filter(Student.id == student_id).first()


def create_student(db: Session, student: StudentCreate):
    """新增学生。

    model_dump() 把 Pydantic 模型转换成字典，
    再作为参数传给 Student 模型，创建数据库记录。
    """
    db_student = Student(**student.model_dump())
    db.add(db_student)      # 把新对象加入当前数据库会话
    db.commit()             # 提交事务，真正写入数据库
    db.refresh(db_student)  # 刷新对象，获取数据库生成的 id 等字段
    return db_student


def update_student(db: Session, db_student: Student, student: StudentUpdate):
    """修改学生信息。

    exclude_unset=True 表示只获取请求中真正传了的字段，
    没传的字段不会出现在字典里，因此不会被修改。
    """
    for key, value in student.model_dump(exclude_unset=True).items():
        setattr(db_student, key, value)  # 逐个字段覆盖成新值

    db.commit()             # 提交事务，保存修改
    db.refresh(db_student)  # 刷新对象，返回数据库中的最新数据
    return db_student


def delete_student(db: Session, db_student: Student):
    """删除学生记录。"""
    db.delete(db_student)   # 把对象标记为删除
    db.commit()             # 提交事务，真正删除记录
