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

        #fix later sooo messy bro
        elif not book["is_available"]:
            user_record = db.execute("SELECT * FROM borrow_records WHERE user_id = ? AND book_id = ?", (user, isbn)).fetchone()
            if user_record is not None:
                message = "You already borrowed this book."
                offer = False
            else: 
                is_waitlist = db.execute("SELECT * FROM waitlist WHERE user_id = ? AND book_id = ?", (user, isbn)).fetchone()
                if is_waitlist is not None:
                    message = "Already in the waiting list."
                    offer = False
                else:
                    offer = True
                    answer = request.form.get("choice")
                    if answer == "yes":
                        db.execute("INSERT INTO waitlist (user_id, book_id) VALUES (?, ?)", (user, isbn))
                        db.commit()
                        message = "added to waitlist."
                    elif answer == "no":
                        message = ""
                        offer = False


        else:
            message = "checkout succesful."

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

@app.route("/returnBook", methods=["GET", "POST"])
def returnBook():
    message = ""
    user = ""
    proceedReturn = False
    borrowedList = []

    if request.method == "POST":
        user = request.form.get("user_id")
        book_id = request.form.get("book_id") 
        db = get_db()

        checkUser = db.execute("SELECT * FROM users WHERE id = ?", (user,)).fetchone()

        if checkUser is None:
            message = "User not found."
        else:
            if book_id:
                record = db.execute("SELECT * FROM borrow_records WHERE user_id = ? AND book_id = ?", (user, book_id)).fetchone()
                if record is None:
                    message = "Book not borrowed."
                else:
                    db.execute("DELETE FROM borrow_records WHERE user_id = ? AND book_id = ?", (user, book_id))
                    db.execute("UPDATE books SET is_available = TRUE WHERE id = ?", (book_id,))
                    db.commit()
                    message = "Book returned."

            borrowedList = db.execute("SELECT * FROM books WHERE id IN (SELECT book_id FROM borrow_records WHERE user_id = ?)", (user,)).fetchall()

            if borrowedList:
                proceedReturn = True
            elif not message:
                message = "No borrowed books found."

        db.close()

    return render_template("returnBook.html", message=message, proceedReturn=proceedReturn, borrowedList=borrowedList, user_id=user)

