FROM python:3.13-slim
WORKDIR /app

COPY app/ .
RUN pip install --no-cache-dir -r requirements.txt

CMD ["gunicorn", "app:application", "--bind", "0.0.0.0:8000"]
