from secrets import token_hex

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = token_hex(32)


@app.route("/")
def index():
    return redirect(url_for("profile" if "username" in session else "login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username == "admin" and password == "1234":
            session["username"] = username
            return redirect(url_for("profile"))
        error = "Неверный логин или пароль."
    return render_template("index.html", error=error)


@app.route("/profile")
def profile():
    if "username" not in session:
        return redirect(url_for("login"))
    return render_template("hello.html", name=session["username"])


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run()
