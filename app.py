from flask import Flask, request, jsonify
import sqlite3

from flask_cors import CORS
app = Flask(__name__)
CORS(app)
DB_PATH = "baby_weights.db"


# ---- DB SETUP ----
def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS weights (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                weight REAL NOT NULL
            )
        """)
        conn.commit()


init_db()


# ---- ADD ENTRY ----
@app.route("/add_weight", methods=["POST"])
def add_weight():
    data = request.get_json()
    date = data.get("date")
    weight = data.get("weight")

    if not date or not weight:
        return jsonify({"error": "Missing date or weight"}), 400

    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("INSERT INTO weights (date, weight) VALUES (?, ?)", (date, weight))
        conn.commit()

    return jsonify({"status": "success"})


# ---- FETCH HISTORY ----
@app.route("/weights", methods=["GET"])
def get_weights():
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("SELECT date, weight FROM weights ORDER BY date ASC")
        rows = c.fetchall()
    return jsonify([{"date": r[0], "weight": r[1]} for r in rows])


if __name__ == "__main__":
    app.run(debug=True)
