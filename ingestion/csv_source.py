import pandas as pd
from sqlalchemy import text
from core.database import engine
import json
from datetime import datetime

CSV_PATH = "/app/data/sample_data.csv"

def load_csv():
    df = pd.read_csv(CSV_PATH)
    return df.to_dict(orient="records")

def store_raw_csv_data(records):
    with engine.begin() as conn:
        for record in records:
            conn.execute(
                text("""
                    INSERT INTO raw_csv_data (source_id, payload, ingested_at)
                    VALUES (:source_id, :payload, :ingested_at)
                """),
                {
                    "source_id": "csv_1",
                    "payload": json.dumps(record),
                    "ingested_at": datetime.utcnow()
                }
            )

if __name__ == "__main__":
    data = load_csv()
    store_raw_csv_data(data)
    print(f"Inserted {len(data)} CSV records into raw_csv_data")
