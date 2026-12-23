from secrets import token_hex

from flask import Flask, render_template, session

app = Flask(__name__)
app.secret_key = token_hex(32)


@app.route("/")
def index():
    session["visits"] = session.get("visits", 0) + 1
    return render_template("index.html")


@app.route("/set/<key>/<value>")
def set_value(key, value):
    if key == "visits":
        try:
            value = int(value)
        except ValueError:
            return "Для счётчика нужно целое число", 400
    session[key] = value
    return render_template("index.html", message="Сохранено")


@app.route("/get/<key>")
def get_value(key):
    return str(session.get(key, "Не найдено")), {"Content-Type": "text/plain; charset=utf-8"}


@app.route("/clear")
def clear():
    session.clear()
    return render_template("index.html", message="Сессия очищена")


if __name__ == "__main__":
    app.run()
