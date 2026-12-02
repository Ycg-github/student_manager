"""
项目核心配置模块。

数据库连接信息统一从项目根目录的 .env 文件读取，
修改数据库地址、账号或密码时，只需要改 .env，不用改动代码。
"""

import os

from dotenv import load_dotenv

# 加载项目根目录下的 .env 文件，把里面的配置项写入环境变量
load_dotenv()

# 逐项读取数据库配置
# os.getenv 的第二个参数是默认值，当 .env 中没有配置对应项时使用
DB_HOST = os.getenv("DB_HOST", "192.168.72.195")      # 数据库服务器 IP
DB_PORT = os.getenv("DB_PORT", "3306")                # 数据库端口
DB_USER = os.getenv("DB_USER", "root")                # 数据库用户名
DB_PASSWORD = os.getenv("DB_PASSWORD", "ycg000987")   # 数据库密码
DB_NAME = os.getenv("DB_NAME", "student")             # 数据库名称

# 拼接 SQLAlchemy 使用的数据库连接地址
# mysql+pymysql：使用 MySQL 数据库和 PyMySQL 驱动
# charset=utf8mb4：保证中文以及 emoji 等特殊字符可以正常存储
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    "?charset=utf8mb4"
)
