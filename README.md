# 学生管理系统（FastAPI + MySQL）

使用 FastAPI + SQLAlchemy + PyMySQL 实现的 student 表增删改查项目。项目启动时会自动创建 `student` 表。

## 项目结构

```
stu/
├── app/
│   ├── __init__.py
│   ├── main.py                  # 项目入口，创建应用、注册路由、启动时建表
│   ├── api/                     # 接口层
│   │   ├── __init__.py
│   │   ├── deps.py              # 公共依赖（数据库会话 get_db）
│   │   ├── router.py            # API 总路由，汇总各业务路由
│   │   └── routes/
│   │       ├── __init__.py
│   │       └── student.py       # 学生增删改查接口
│   ├── core/                    # 核心配置层
│   │   ├── __init__.py
│   │   └── config.py            # 数据库连接配置
│   ├── db/                      # 数据库基础层
│   │   ├── __init__.py
│   │   ├── base.py              # SQLAlchemy Base
│   │   └── session.py           # 数据库引擎、会话工厂
│   ├── models/                  # 数据模型层
│   │   ├── __init__.py
│   │   └── student.py           # student 表模型
│   ├── schemas/                 # 数据校验层
│   │   ├── __init__.py
│   │   └── student.py           # 学生请求/响应模型
│   └── crud/                    # 数据操作层
│       ├── __init__.py
│       └── student.py           # 学生数据库操作
├── .env                         # 数据库连接信息
├── .dockerignore                # Docker 构建时排除的文件
├── Dockerfile                   # Docker 镜像构建文件
├── requirements.txt             # 本地开发依赖
├── requirements-prod.txt        # Docker 镜像使用的生产依赖
├── run.py                       # 一键启动脚本
└── README.md
```

各层职责：

- `api`：接收 HTTP 请求、校验参数、返回响应
- `core`：读取配置
- `db`：创建数据库引擎和会话，不包含业务逻辑
- `models`：定义数据库表结构
- `schemas`：定义接口的请求/响应格式
- `crud`：封装数据库增删改查操作

## 环境要求

- Python 3.10+
- MySQL 5.7 / 8.0
- 数据库 `student` 已存在（表不存在会自动创建）

## 安装与启动

```bash
# 1. 创建虚拟环境（已存在可跳过）
python -m venv .venv

# 2. 激活虚拟环境
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Windows CMD:
.venv\Scripts\activate.bat
# macOS / Linux:
source .venv/bin/activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 启动项目
python run.py
```

也可以直接使用 uvicorn 启动：

```bash
uvicorn app.main:app --reload
```

启动成功后访问：

- 接口文档（Swagger）：<http://127.0.0.1:8000/docs>
- 接口文档（ReDoc）：<http://127.0.0.1:8000/redoc>

## Docker 部署

项目根目录已提供 `Dockerfile` 和 `.dockerignore`。镜像基于 `python:3.13-alpine`，并只安装生产依赖，体积比普通 `python:3.13-slim` 镜像更小。

### 1. 构建镜像

```bash
docker build -t student-api .
```

### 2. 运行容器

推荐通过 `--env-file` 在运行时传入数据库配置，避免把密码打进镜像：

```powershell
docker run -d --name student-api --env-file .env -p 8000:8000 student-api
```

如果不传 `--env-file`，程序会使用 `app/core/config.py` 中的默认配置。

### 3. 查看镜像和运行状态

```powershell
docker images student-api
docker ps
docker logs -f student-api
```

容器内置了健康检查，会定期访问 `/health`。接口地址：

- <http://127.0.0.1:8000/docs>
- <http://127.0.0.1:8000/health>

### 4. 停止和删除容器

```powershell
docker stop student-api
docker rm student-api
```

### 镜像体积优化说明

- 基础镜像使用 Alpine，而不是 Debian slim。
- 使用 `requirements-prod.txt`，不安装 `uvicorn[standard]` 中的 `uvloop`、`httptools`、`watchfiles` 等开发/热重载依赖。
- 安装依赖时使用 `--no-cache-dir --no-compile`，不保留 pip 缓存和 `.pyc` 文件。
- 构建完成后删除 pip、setuptools、wheel、ensurepip、测试和图形库等运行时不需要的文件。
- 只复制 `app` 目录，不复制 `.venv`、`.env`、README 等无关文件。
- 运行用户为非 root 用户，且不创建 home 目录。

### 注意事项

- `.env` 已被 `.dockerignore` 排除，不会被打进镜像。
- 容器需要能访问 `192.168.72.195:3306`；如果 MySQL 运行在宿主机上，可把 `DB_HOST` 改为 `host.docker.internal`。
- 确保 MySQL 用户允许容器所在网段连接。
- 生产镜像中没有 pip，后续安装依赖请重新构建镜像。

## 接口说明

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| POST | `/students` | 新增学生 |
| GET | `/students` | 查询学生列表 |
| GET | `/students/{student_id}` | 根据 id 查询学生 |
| PUT | `/students/{student_id}` | 修改学生信息（可只传需要修改的字段） |
| DELETE | `/students/{student_id}` | 删除学生 |

### 请求示例

新增学生：

```bash
curl -X POST http://127.0.0.1:8000/students \
  -H "Content-Type: application/json" \
  -d '{"name": "张三", "age": 20, "birthday": "2005-06-01"}'
```

修改学生（只传要修改的字段）：

```bash
curl -X PUT http://127.0.0.1:8000/students/1 \
  -H "Content-Type: application/json" \
  -d '{"age": 21}'
```

### 请求 / 响应字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| id | int | 主键，自增，新增时无需传递 |
| name | string | 学生姓名，必填，最长 50 个字符 |
| age | int | 学生年龄，不传默认为 18 |
| birthday | string(date) | 学生生日，格式 `YYYY-MM-DD`，可为空 |

## 配置说明

数据库连接信息在 `.env` 文件中修改，无需改动代码：

```dotenv
DB_HOST=192.168.72.195
DB_PORT=3306
DB_USER=root
DB_PASSWORD=ycg000987
DB_NAME=student
```
