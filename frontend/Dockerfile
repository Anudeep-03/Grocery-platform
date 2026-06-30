FROM python:3.12-slim
WORKDIR /app/frontend
RUN apt-get update && apt-get install -y unzip curl && rm -rf /var/lib/apt/lists/*
COPY frontend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY frontend/ .
ENV PYTHONPATH=/app/frontend
EXPOSE 3000 8000
CMD ["reflex", "run", "--env", "prod"]
