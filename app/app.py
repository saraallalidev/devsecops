import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
DB = "/tmp/app.db"


def db():
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY, title TEXT)")
    return con


@app.after_request
def security_headers(resp):
    resp.headers["X-Content-Type-Options"] = "nosniff"
    resp.headers["X-Frame-Options"] = "DENY"
    resp.headers["Content-Security-Policy"] = "default-src 'self'; frame-ancestors 'none'; form-action 'self'"
    return resp


@app.get("/")
def home():
    return "<h1>PFA DevSecOps demo</h1><a href='/api/tasks'>Tasks API</a>"


@app.get("/api/tasks")
def list_tasks():
    q = request.args.get("q", "")
    con = db()
    rows = con.execute("SELECT id, title FROM tasks WHERE title LIKE ?", (f"%{q}%",)).fetchall()
    con.close()
    return jsonify([{"id": r[0], "title": r[1]} for r in rows])


@app.post("/api/tasks")
def add_task():
    title = (request.get_json(silent=True) or {}).get("title", "")
    if not isinstance(title, str) or not title.strip():
        return jsonify(error="title required"), 400
    con = db()
    with con:
        con.execute("INSERT INTO tasks(title) VALUES (?)", (title,))
    con.close()
    return jsonify(status="created"), 201
