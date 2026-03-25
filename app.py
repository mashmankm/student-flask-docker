from flask import Flask, render_template, request, redirect, session
import pandas as pd

app = Flask(__name__)

app.secret_key = "abc123"

users = pd.read_excel("/Users/maheshkm/student-flask-app/data/users.xlsx")
marks = pd.read_excel("data/marks.xlsx")
attendance = pd.read_excel("data/attendance.xlsx")


@app.route("/", methods=["GET","POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = users[
            (users["username"] == username) &
            (users["password"] == password)
        ]
        

        if not user.empty:

            session["user"] = username

            return redirect("/dashboard")

        else:

            return "Invalid Login"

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


app.run(host="0.0.0.0",port=5000)