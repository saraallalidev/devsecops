# Deliberately vulnerable, for the demo only
import sqlite3
from flask import request
from app.app import app

API_KEY = "sk_demo_9fQ2mZ7xLp4RtV8nKc3WbY6hJd1sGa5e"  # fake secret

@app.get("/api/search")
def search():
    q = request.args.get("q", "")
    con = sqlite3.connect("/tmp/app.db")
    return str(con.execute(f"SELECT * FROM tasks WHERE title = '{q}'").fetchall())
