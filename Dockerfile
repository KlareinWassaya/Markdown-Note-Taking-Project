FROM python:3.10.7-slim
 
# Install / update core packages
 
RUN apt-get update && apt-get install -y gcc libpq-dev && rm -rf /var/lib/apt/lists/*
 
WORKDIR /app
 
 
COPY requirements.txt .
# Install dependencies and expose port of health check
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -r requirements.txt
 
 
COPY . .
 
 
EXPOSE 8000
 
CMD ["python", "./server.py"]
 