
from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("nova_feedback.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rating INTEGER NOT NULL,
            experience TEXT,
            comment TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/feedback", methods=["POST"])
def feedback():
    data = request.get_json(silent=True) or {}

    rating = data.get("rating")
    experience = data.get("experience", "")
    comment = data.get("comment", "")

    if not isinstance(rating, int) or not 1 <= rating <= 5:
        return jsonify({"message": "Invalid rating"}), 400

    conn = sqlite3.connect("nova_feedback.db")
    conn.execute(
        "INSERT INTO feedback (rating, experience, comment) VALUES (?, ?, ?)",
        (rating, experience, comment)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Thank you for your feedback!"})

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
