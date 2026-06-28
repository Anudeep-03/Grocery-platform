FROM python:3.12-slim
WORKDIR /app
RUN pip install reflex
COPY frontend/ ./frontend
ENV PYTHONPATH=/app
EXPOSE 3000 8000
CMD ["reflex", "run"]
