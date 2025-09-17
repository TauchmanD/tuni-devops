FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

ENV PORT=8002 DATA_DIR=/data
CMD ["sh","-c","gunicorn -w 1 -b 0.0.0.0:${PORT} app:app"]