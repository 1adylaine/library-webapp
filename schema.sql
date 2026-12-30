CREATE TABLE books (
    id INT PRIMARY KEY,
    title NAME NOT NULL,
    author NAME NOT NULL,
    is_available BOOLEAN NOT NULL DEFAULT TRUE
);

INSERT INTO books (id, title, author, is_available) VALUES
(1001, 'The Notebook', 'Nicholas Sparks', TRUE),
(1002, 'It Ends with Us', 'Colleen Hoover', TRUE),
(1003, 'Me Before You', 'Jojo Moyes', TRUE),
(1004, 'The Fault in Our Stars', 'John Green', TRUE),
(1005, 'After', 'Anna Todd', TRUE),
(1006, 'Dracula', 'Bram Stoker', TRUE),
(1007, 'Frankenstein', 'Mary Shelley', TRUE),
(1008, 'Carrie', 'Stephen King', TRUE),
(1009, 'It', 'Stephen King', TRUE),
(1010, 'Coraline', 'Neil Gaiman', TRUE),
(1011, 'Inferno', 'Dan Brown', TRUE),
(1012, 'The Reversal', 'Michael Connelly', TRUE),
(1013, 'In The Woods', 'Tana French', TRUE),
(1014, 'Magpie Murders', 'Anthony Horowits', TRUE),
(1015, 'The Cuckoos Calling', 'Robert Galbraith', TRUE),
(1016, 'Solaris', 'Stanislaw Lem', TRUE),
(1017, '2001', 'Arthur C. Clarke', TRUE),
(1018, 'Wool', 'Hugh Howey', TRUE),
(1019, 'Leviathan', 'Scott Westerfeld', TRUE),
(1020, 'Robot', 'Adam Wisniewski Snerg', TRUE);

CREATE TABLE users (
    id INT PRIMARY KEY
);

CREATE TABLE borrow_records (
    user_id INT NOT NULL,
    book_id INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (book_id) REFERENCES books(id)
);

CREATE TABLE waitlist (
    id INTEGER PRIMARY KEY,
    user_id INT NOT NULL,
    book_id INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (book_id) REFERENCES books(id)
);
--every changes:
--rm library.db
--python -c "import sqlite3; sqlite3.connect('library.db').executescript(open('schema.sql').read())"

