import requests
from sqlalchemy import text
from core.database import engine
from psycopg2.extras import Json

API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_api_data():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def store_raw_api_data(records):
    with engine.begin() as conn:
        for record in records:
            conn.execute(
                text(
                    """
                    INSERT INTO raw_api_data (source_id, payload)
                    VALUES (:source_id, :payload)
                    """
                ),
                {
                    "source_id": str(record.get("id")),
                    "payload": Json(record)
                }
            )


if __name__ == "__main__":
    data = fetch_api_data()
    store_raw_api_data(data)
    print(f"Inserted {len(data)} API records into raw_api_data")
