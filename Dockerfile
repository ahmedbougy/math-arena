FROM python:3.13-slim
RUN useradd -m -u 1000 appuser

WORKDIR /app

ENV FLASK_APP="app:create_app()"
ENV HOME=/home/appuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /app/data && chown -R appuser:appuser /app && chmod +x entrypoint.sh

USER appuser
CMD ["./entrypoint.sh"]