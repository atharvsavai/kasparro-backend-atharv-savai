from fastapi import FastAPI, Query, HTTPException
from sqlalchemy import text
from core.database import engine

app = FastAPI(title="Kasparro Backend API")


# --------------------
# Health Check
# --------------------
@app.get("/")
def health_check():
    return {"status": "ok"}


# --------------------
# Get API Users (RAW DATA)
# --------------------
@app.get("/api/users")
def get_api_users(limit: int = Query(10, ge=1, le=100)):
    try:
        with engine.connect() as conn:
            result = conn.execute(
                text("""
                    SELECT id, payload, source_id, ingested_at
                    FROM raw_api_data
                    ORDER BY id DESC
                    LIMIT :limit
                """),
                {"limit": limit}
            )

            rows = result.fetchall()

            return [
                {
                    "id": row.id,
                    "source_id": row.source_id,
                    "payload": row.payload,
                    "ingested_at": row.ingested_at
                }
                for row in rows
            ]

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
