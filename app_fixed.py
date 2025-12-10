# app_fixed.py
from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)
DB = "users.db"

def query_parameterized(username, password):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    # SAFE: parameterized query (no string concatenation)
    cur.execute("SELECT id FROM users WHERE username = ? AND password = ?", (username, password))
    row = cur.fetchone()
    conn.close()
    return row

@app.route("/", methods=["GET", "POST"])
def login():
    message = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        user = query_parameterized(username, password)
        if user:
            message = f"Login successful! user id = {user[0]}"
        else:
            message = "Login failed!"
    return render_template("login.html", message=message)

if __name__ == "__main__":
    app.run(port=5001, debug=True)
