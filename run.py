"""
项目启动脚本。

在项目根目录执行 python run.py 即可启动服务。
"""

import uvicorn

if __name__ == "__main__":
    # app.main:app 表示 app/main.py 文件中的 app 对象
    # host=0.0.0.0 允许局域网内其他电脑访问
    # reload=True 表示修改代码后服务会自动重启（开发环境使用）
    uvicorn.run("app.main:app", host="0.0.0.0", port=9000, reload=True)
