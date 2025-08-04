import psycopg2
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from lib.config import settings


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/ping")
def ping():
    return {
        "message": "pong"
    }


@app.get("/db-status")
def db_status():
    try:
        conn = psycopg2.connect(
            dbname=settings.POSTGRES_DB,
            user=settings.POSTGRES_USER,
            password=settings.POSTGRES_PASSWORD,
            host=settings.POSTGRES_SERVER,
            port=settings.POSTGRES_PORT
        )
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version = cur.fetchone()
        cur.close()
        conn.close()
        return {
            "db_version": version[0]
        }
    except Exception as e:
        return {
            "error": str(e)
        }
