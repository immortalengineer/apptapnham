FROM python:3.11-slim

WORKDIR /app

# Cài lib hệ thống cần cho OpenCV / Torch / YOLO
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Cài thư viện Python
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ source
COPY . .

# Mở cổng Flask (sửa nếu app bạn không dùng 5000)
EXPOSE 5000

# Chạy app
CMD ["python", "app.py"]
