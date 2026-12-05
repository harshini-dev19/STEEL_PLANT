from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "secret123"

# -------------------------------
# DB CONNECTION
# -------------------------------
def get_db():
    return sqlite3.connect("database.db")


# -------------------------------
# SETUP DATABASE
# -------------------------------
def setup_database():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT,
        password TEXT,
        role TEXT
    )
    """)

    cursor.execute("DELETE FROM users")

    cursor.execute("INSERT INTO users VALUES (NULL, 'admin@gmail.com', '123', 'admin')")
    cursor.execute("INSERT INTO users VALUES (NULL, 'emp@gmail.com', '123', 'employee')")
    cursor.execute("INSERT INTO users VALUES (NULL, 'worker@gmail.com', '123', 'worker')")
    cursor.execute("INSERT INTO users VALUES (NULL, 'trainer@gmail.com', '123', 'trainer')")

    conn.commit()
    conn.close()


# -------------------------------
# ROUTES
# -------------------------------

# LOGIN PAGE
@app.route('/')
def home():
    return render_template('auth/login.html')


# LOGIN LOGIC
@app.route('/login', methods=['POST'])
def login():
    email = request.form['email']
    password = request.form['password']
    role = request.form['role']

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=? AND role=?",
        (email, password, role)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return redirect(f"/dashboard/{role}")
    else:
        return "Login Failed ❌"


# DASHBOARD ROUTES
@app.route('/dashboard/<role>')
def dashboard(role):
    return render_template(f"dashboard/{role}.html")


# -------------------------------
# RUN APP
# -------------------------------
if __name__ == "__main__":
    setup_database()
    app.run(debug=True)