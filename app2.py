from flask import Flask, render_template, request, redirect, session
import pandas as pd

app = Flask(__name__)

app.secret_key = "abc123"

users = pd.read_excel("data/users.xlsx")
marks = pd.read_excel("data/marks.xlsx")
attendance = pd.read_excel("data/attendance.xlsx")


@app.route("/", methods=["GET","POST"])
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


@app.route("/dashboard")

def dashboard():

    if "user" not in session:

        return redirect("/")

    username = session["user"]

    m = marks[marks["username"] == username]

    a = attendance[attendance["username"] == username]

    return render_template(

        "dashboard.html",

        username=username,

        marks=m.to_dict(orient="records"),

        attendance=a.to_dict(orient="records")
    )


@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)