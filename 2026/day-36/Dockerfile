#Stage 1: Builder
FROM python:3.13-alpine AS builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --target=/dependencies -r requirements.txt

#Stage 2: Runner
FROM python:3.13-alpine AS runner

WORKDIR /app

# Create a non-root user and group
RUN addgroup -S demo && adduser -S demo -G demo

COPY --from=builder /dependencies /dependencies

ENV PYTHONPATH=/dependencies

COPY --chown=demo:demo . .

RUN chown demo:demo /app

USER demo

EXPOSE 5000

CMD ["python","app.py"]
