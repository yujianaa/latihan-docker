import os
import psycopg
from flask import Flask, jsonify

app = Flask(__name__)


def get_db_connection():
    return psycopg.connect(
        host=os.environ.get("DB_HOST", "db"),
        port=int(os.environ.get("DB_PORT", "5432")),
        dbname=os.environ.get("DB_NAME", "db_latihan"),
        user=os.environ.get("DB_USER", "praktikan"),
        password=os.environ.get("DB_PASSWORD", ""),
    )


@app.route("/health")
def health():
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
        return jsonify({"status": "ok"}), 200
    except Exception as exc:
        return jsonify({"status": "error", "detail": str(exc)}), 500


@app.route("/")
def index():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS catatan (
                    id SERIAL PRIMARY KEY,
                    pesan TEXT NOT NULL
                );
                """
            )
            cur.execute("SELECT COUNT(*) FROM catatan;")
            total_rows = cur.fetchone()[0]
            conn.commit()
    return jsonify({"jumlah_baris_catatan": total_rows}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
