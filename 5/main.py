from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def add_message(username, message):
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute("INSERT INTO zinutes VALUES (?, ?)", (username, message))
    con.commit()
    
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        username = request.form.get("username")
        message = request.form.get("message")
        responce = "Zinute buvo pateikta"
        return render_template("index.html", responce=responce)
    return render_template("index.html")

app.run()
