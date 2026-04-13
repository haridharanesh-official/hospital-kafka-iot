from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

@app.route("/patients")
def get_data():
    conn = sqlite3.connect('../database/hospital.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM vitals ORDER BY timestamp DESC LIMIT 10")
    rows = cursor.fetchall()

    return jsonify(rows)

app.run(host="0.0.0.0", port=5000)
