"""API de notes. Version corrigée."""
import os
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
API_KEY = os.environ.get("API_KEY", "")
DB = "/tmp/notes.db"

def db():
    c = sqlite3.connect(DB)
    c.execute("CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY, text TEXT)")
    return c

@app.get("/")
def index():
    return """<h1>Notes</h1><form method=post action=/notes><input name=text><button>Ajouter</button></form><a href=/notes>Liste</a>"""

@app.post("/notes")
def add():
    with db() as c:
        c.execute("INSERT INTO notes(text) VALUES (?)", (request.form.get("text", ""),))
    return jsonify(ok=True), 201

@app.get("/notes")
def search():
    q = request.args.get("q", "")
    with db() as c:
        rows = c.execute("SELECT id, text FROM notes WHERE text LIKE ?", (f"%{q}%",)).fetchall()
    return jsonify(rows)

if __name__ == "__main__":
    app.run()
