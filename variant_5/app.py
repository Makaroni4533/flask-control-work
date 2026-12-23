from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            return render_template("index.html", error="Введите имя."), 400
        return redirect(url_for("hello", name=name))
    return render_template("index.html")


@app.route("/hello/<path:name>")
def hello(name):
    return render_template("hello.html", name=name)


if __name__ == "__main__":
    app.run()
