from flask import Flask, render_template, request, redirect, session
import pandas as pd

app = Flask(__name__)

app.secret_key = "abc123"


def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        username = str(username).strip()
        password = str(password).strip()

        users["username"] = users["username"].astype(str).str.strip()
        users["password"] = users["password"].astype(str).str.strip()

        user = users[
            (users["username"] == username) &
            (users["password"] == password)
        ]

        if len(user) > 0:

            session["user"] = username

            return redirect("/dashboard")

        else:

            return "Invalid login"

    return render_template("login.html")