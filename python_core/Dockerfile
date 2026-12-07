# python_core/Dockerfile

FROM python:3.9-slim

# Install system dependencies
# ✅ HNA FIN KAN L-MOCHKIL: Beddelna libgl1-mesa-glx b libgl1
RUN apt-get update && apt-get install -y \
    cmake \
    build-essential \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "-u", "main.py"]