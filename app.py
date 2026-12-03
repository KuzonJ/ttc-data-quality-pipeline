import sqlite3
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder="static")

def q(sql):
    con = sqlite3.connect("dq.db")
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(sql).fetchall()]
    con.close()
    return rows

@app.route("/")
def home():
    return send_from_directory("static", "index.html")

@app.route("/api/summary")
def summary():
    return jsonify(q("SELECT * FROM summary"))

@app.route("/api/checks")
def checks():
    return jsonify(q("SELECT * FROM checks"))

@app.route("/api/daily")
def daily():
    return jsonify(q("SELECT * FROM daily ORDER BY date"))

@app.route("/api/rejected")
def rejected():
    return jsonify(q("SELECT date, route, delay_min, incident, reason FROM rejected LIMIT 50"))

if __name__ == "__main__":
    app.run(debug=True)
