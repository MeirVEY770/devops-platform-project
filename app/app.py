from flask import Flask, jsonify, Response
import os
import psycopg2
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "appdb")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppassword")

REQUEST_COUNT = Counter("http_requests_total", "Total HTTP Requests")


def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )


@app.route("/")
def home():
    REQUEST_COUNT.inc()
    return jsonify({
        "message": "DevOps platform project is running",
        "database_host": DB_HOST
    })


@app.route("/health")
def health():
    REQUEST_COUNT.inc()
    return jsonify({"status": "ok"})


@app.route("/db-check")
def db_check():
    REQUEST_COUNT.inc()
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT version();")
        db_version = cur.fetchone()
        cur.close()
        conn.close()

        return jsonify({
            "status": "connected",
            "db_version": db_version[0]
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
