# syntax=docker/dockerfile:1

# 使用 Alpine 版 Python，比 slim 镜像更小
FROM python:3.13-alpine

# Python 运行环境配置：
# PYTHONDONTWRITEBYTECODE=1：运行时不生成 .pyc 文件
# PYTHONUNBUFFERED=1：日志立即输出，方便 docker logs 查看
# PIP_NO_CACHE_DIR=1：不保留 pip 缓存
# PIP_DISABLE_PIP_VERSION_CHECK=1：不检查 pip 版本，减少网络请求
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# 只安装生产依赖：
# - 使用 requirements-prod.txt，不安装 uvicorn[standard] 的热重载等开发依赖
# - --no-compile 不生成 .pyc 文件，进一步减小体积
# - 安装完成后删除 pip、setuptools、wheel、缓存和 Python 自带的测试/图形库
COPY requirements-prod.txt /tmp/requirements-prod.txt
RUN pip install --no-cache-dir --no-compile -r /tmp/requirements-prod.txt \
    && rm -f /tmp/requirements-prod.txt \
    && rm -rf /root/.cache \
              /usr/local/lib/python3.13/site-packages/pip* \
              /usr/local/lib/python3.13/site-packages/setuptools* \
              /usr/local/lib/python3.13/site-packages/wheel* \
              /usr/local/lib/python3.13/ensurepip \
              /usr/local/lib/python3.13/test \
              /usr/local/lib/python3.13/idlelib \
              /usr/local/lib/python3.13/tkinter \
              /usr/local/lib/python3.13/lib-dynload/_tkinter* \
              /usr/local/bin/pip* \
              /usr/local/bin/wheel* \
              /usr/local/bin/easy_install* \
    && addgroup -S appuser \
    && adduser -S -G appuser -H -s /sbin/nologin appuser

# 创建非 root 用户，不创建 home 目录，减小体积
# RUN addgroup -S appuser \
#     && adduser -S -G appuser -H -s /sbin/nologin appuser

# 复制项目代码，并设置文件所有者为 appuser
COPY --chown=appuser:appuser app ./app

# 使用非 root 用户运行
USER appuser

EXPOSE 8000

# 健康检查：定期访问 /health 接口
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)"

# 启动 FastAPI 服务（生产环境不使用 run.py，因为其中启用了 reload）
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
