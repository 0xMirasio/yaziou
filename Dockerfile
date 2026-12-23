FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=4180 \
    DB_PATH=/app/data/yaziou.sqlite3

WORKDIR /app
RUN pip install --no-cache-dir --root-user-action=ignore pywebpush==2.5.0
COPY server/ /app/server/
COPY public/ /app/public/
RUN useradd --uid 1000 --create-home app && mkdir /app/data && chown app /app/data
USER app

EXPOSE 4180
HEALTHCHECK --interval=30s --timeout=4s CMD python3 -c "import urllib.request;urllib.request.urlopen('http://127.0.0.1:4180/api/health')"
CMD ["python3", "server/app.py"]
