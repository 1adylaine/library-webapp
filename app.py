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
    offer = False
    user = ""
    isbn = ""

    if request.method == "POST":
        user = request.form.get("user_id")
        isbn = request.form.get("book_id")
        db = get_db()

        user_id = db.execute("SELECT * FROM users WHERE id = ?", (user,)).fetchone()
        if user_id is None:
            db.execute("INSERT INTO users (id) VALUES (?)", (user,))


        book = db.execute("SELECT * FROM books WHERE id = ?", (isbn,)).fetchone()
        if book is None:
            message = "book not found."
        elif not book["is_available"]:
            message = "book is not available."
            #queque later
            offer = True

            answer = request.form.get("choice")
            if answer == "yes":
                db.execute("INSERT INTO waitlist (user_id, book_id) VALUES (?, ?)", (user, isbn))
                db.commit()
                message = "added to waitlist."
            elif answer == "no":
                pass


        else:
            message = "book found."

            #give upto 3 slot for each user
            count = db.execute("SELECT COUNT(*) FROM borrow_records WHERE user_id = ?", (user,)).fetchone()[0]
            if count >= 3:
                message = "Limit reached."
            else:
                db.execute("UPDATE books SET is_available = FALSE WHERE id = ?", (isbn,))
                db.execute("INSERT INTO borrow_records (user_id, book_id) VALUES (?, ?)", (user, isbn))
                db.commit()

        db.close()
    
    return render_template("checkout.html", message=message, offer=offer, user_id=user, book_id=isbn)