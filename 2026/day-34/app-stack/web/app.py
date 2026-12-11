from flask import Flask
import psycopg2
import os
import redis

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World! Welcome to my Docker App Stack."

@app.route("/db")
def database():
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        conn.close()
        return "PostgreSQL connected successfully!"

    except Exception as e:
        print(e)
        return "Database connection failed", 500

@app.route("/cache")
def cache():
    try:
        r = redis.Redis(
            host=os.getenv("REDIS_HOST"),
            port=int(os.getenv("REDIS_PORT"))
        )

        visits = r.incr("visits")

        return f"Redis connected successfully! Total visits: {visits}"

    except Exception as e:
        print(e)
        return "Redis connection failed", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
