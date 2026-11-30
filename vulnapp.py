# app.py — intentionally vulnerable demo (educational use only)
# Run locally only: python app.py
# Do not expose to the internet.

import os
import sqlite3
from flask import Flask, request, send_file

app = Flask(__name__)

@app.before_request
def initialize_database():
    conn = sqlite3.connect("demo.db")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)"
    )
    conn.execute(
        "INSERT OR IGNORE INTO users (id, name) VALUES (1, 'training-user')"
    )
    conn.commit()
    conn.close()

@app.route("/")
def index():
    return """
    <h1>DevSecOps Practice Lab</h1>
    <ul>
      <li><a href="/search?q=training">Search</a></li>
      <li><a href="/download?name=demo.db">Download file</a></li>
    </ul>
    """

@app.route("/search")
def search():
    query = request.args.get("q", "")

    # Intentionally vulnerable: SQL injection
    conn = sqlite3.connect("demo.db")
    sql = f"SELECT * FROM users WHERE name LIKE '%{query}%'"
    rows = conn.execute(sql).fetchall()
    conn.close()

    # Intentionally vulnerable: reflected XSS
    return f"<p>Results for: {query}</p><pre>{rows}</pre>"

@app.route("/download")
def download():
    name = request.args.get("name", "")

    # Intentionally vulnerable: path traversal
    # This example is limited to the repository directory.
    return send_file(os.path.join(os.getcwd(), name))

@app.route("/admin")
def admin():
    # Intentionally vulnerable: missing authorization
    return "<h1>Admin panel</h1><p>Training endpoint</p>"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)