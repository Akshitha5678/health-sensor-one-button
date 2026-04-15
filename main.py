import os
from pathlib import Path

import psycopg2
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI()


@app.on_event("startup")
def startup() -> None:
    conn = psycopg2.connect(DATABASE_URL)
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS clicks (
                    id SERIAL PRIMARY KEY,
                    message TEXT NOT NULL,
                    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
                )
                """
            )
        conn.commit()
    finally:
        conn.close()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/click")
def click() -> dict[str, bool]:
    conn = psycopg2.connect(DATABASE_URL)
    try:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO clicks (message) VALUES (%s)", ("clicked",))
        conn.commit()
        return {"ok": True}
    finally:
        conn.close()


static_dir = Path(__file__).resolve().parent / "frontend"
app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")
