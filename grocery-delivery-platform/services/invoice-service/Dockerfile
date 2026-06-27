FROM python:3.12-slim
WORKDIR /app
COPY services/invoice-service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY services/invoice-service/app ./app
COPY common ./common
ENV PYTHONPATH=/app
EXPOSE 8005
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8005"]
