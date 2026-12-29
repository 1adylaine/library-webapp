import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

def get_db():
    db = sqlite3.connect("library.db")
    db.row_factory = sqlite3.Row
    return db

@app.route("/")
def index():
    db = get_db()
    books = db.execute("SELECT * FROM books").fetchall()
    db.close()
    return render_template("index.html", books=books) 

@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    message = ''
    if request.method == "POST":
        user = request.form.get("user_id")
        isbn = request.form.get("book_id")

        db = get_db()
        book = db.execute("SELECT * FROM books WHERE id = ?", (isbn,)).fetchone()
        

        if book is None:
            message = "book not found."
        elif not book["is_available"]:
            message = "book is not available."
            #queque later
        else:
            message = "book found."
            db.execute("INSERT INTO users (id, book_id) VALUES (?, ?)", (user, isbn))
            db.execute("UPDATE books SET is_available = FALSE WHERE id = ?", (isbn,))
            db.commit()
            
        db.close()

    return render_template("checkout.html", message=message)