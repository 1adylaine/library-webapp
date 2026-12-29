import sqlite3
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    db = sqlite3.connect("library.db")
    db.row_factory = sqlite3.Row
    books = db.execute("SELECT * FROM books").fetchall()
    db.close()
    return render_template("index.html", books=books) 
