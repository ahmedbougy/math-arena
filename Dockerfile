FROM python:3.13-slim

WORKDIR /app

ENV FLASK_APP="app:create_app()"

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

COPY entrypoint.sh .
RUN chmod +x entrypoint.sh

CMD ["./entrypoint.sh"]
VOLUME ["/app/data"]

RUN mkdir -p /app/data