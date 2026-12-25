from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
import sqlite3
import os
from pathlib import Path

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "local-development-key-change-for-production")
DB = Path("portfolio.db")

def init_db():
    with sqlite3.connect(DB) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()
    if not all([name, email, message]):
        flash("እባክህ/እባክሽ ሁሉንም ቦታ ሙላ።")
        return redirect(url_for("home") + "#contact")
    with sqlite3.connect(DB) as con:
        con.execute("INSERT INTO messages (name, email, message) VALUES (?, ?, ?)",
                    (name, email, message))
    flash("መልዕክትህ/ሽ ተቀብሏል። አመሰግናለሁ!")
    return redirect(url_for("home") + "#contact")

@app.route("/cv")
def cv():
    return send_from_directory("static/files", "Dagmawit-Mekuria-CV.pdf", as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
