FROM python:3.11-slim
WORKDIR /app
COPY rest_server.py .
RUN pip install fastapi uvicorn requests
CMD ["uvicorn", "rest_server:app", "--host", "0.0.0.0", "--port", "8000"]
