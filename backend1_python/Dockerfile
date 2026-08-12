ARG PYTHON_VERSION=2.6
FROM python:${PYTHON_VERSION}-slim
WORKDIR /app
COPY . .
EXPOSE 5001
CMD ["python","celery_app.py"]
