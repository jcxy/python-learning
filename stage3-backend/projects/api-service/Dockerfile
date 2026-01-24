# 使用Python官方镜像作为基础镜像
FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 安装Python依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制项目文件
COPY . .

# 创建.env文件（如果不存在）
RUN if [ ! -f ".env" ]; then \
    echo "APP_NAME=API Service" > .env && \
    echo "DEBUG=False" >> .env && \
    echo "HOST=0.0.0.0" >> .env && \
    echo "PORT=8000" >> .env && \
    echo "DATABASE_URL=postgresql://postgres:postgres@db:5432/api_service" >> .env && \
    echo "REDIS_URL=redis://redis:6379/0" >> .env && \
    echo "SECRET_KEY=your-secret-key-change-in-production" >> .env && \
    echo "ALGORITHM=HS256" >> .env && \
    echo "ACCESS_TOKEN_EXPIRE_MINUTES=30" >> .env && \
    echo "LOG_LEVEL=INFO" >> .env; \
fi

# 暴露端口
EXPOSE 8000

# 运行应用
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
