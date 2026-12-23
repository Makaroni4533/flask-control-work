from datetime import datetime, timezone

from flask import Flask, abort, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False, unique=True)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, default="")
    done = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    category_id = db.Column(db.Integer, db.ForeignKey("category.id"), nullable=False)
    category = db.relationship("Category")


def create_app(database_uri="sqlite:///todo.db"):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = database_uri
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)

    with app.app_context():
        db.create_all()
        if not db.session.execute(db.select(Category)).scalars().first():
            db.session.add_all(Category(name=name) for name in ("Учёба", "Дом", "Работа"))
            db.session.commit()

    def categories():
        return db.session.execute(db.select(Category).order_by(Category.id)).scalars().all()

    @app.route("/")
    def index():
        return redirect(url_for("tasks"))

    @app.route("/tasks")
    def tasks():
        items = db.session.execute(db.select(Task).order_by(Task.id.desc())).scalars().all()
        return render_template("tasks.html", tasks=items, categories=categories(), heading="Все задачи")

    @app.route("/tasks/add", methods=["GET", "POST"])
    def add_task():
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            category_id = request.form.get("category_id", type=int)
            category = db.session.get(Category, category_id) if category_id is not None else None
            if not title or len(title) > 200 or category is None:
                return render_template("add.html", categories=categories(), error="Укажите название до 200 символов и категорию."), 400
            db.session.add(Task(title=title, description=description, category=category))
            db.session.commit()
            return redirect(url_for("tasks"))
        return render_template("add.html", categories=categories())

    @app.route("/tasks/<int:id>/toggle", methods=["POST"])
    def toggle(id):
        task = db.get_or_404(Task, id)
        task.done = not task.done
        db.session.commit()
        return redirect(url_for("tasks"))

    @app.route("/tasks/<int:id>/delete", methods=["POST"])
    def delete(id):
        task = db.get_or_404(Task, id)
        db.session.delete(task)
        db.session.commit()
        return redirect(url_for("tasks"))

    @app.route("/categories/<int:id>")
    def category_tasks(id):
        category = db.get_or_404(Category, id)
        items = db.session.execute(db.select(Task).where(Task.category_id == id).order_by(Task.id.desc())).scalars().all()
        return render_template("tasks.html", tasks=items, categories=categories(), heading=f"Категория: {category.name}")

    return app


if __name__ == "__main__":
    create_app().run()
