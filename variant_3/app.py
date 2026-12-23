from secrets import token_hex

from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import EmailField, IntegerField, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange

app = Flask(__name__)
app.secret_key = token_hex(32)

required = DataRequired(message="Заполните поле.")


class RegistrationForm(FlaskForm):
    username = StringField("Имя", [
        required, Length(min=3, message="Введите хотя бы 3 символа.")
    ])
    email = EmailField("Почта", [required, Email(message="Проверьте адрес почты.")])
    password = PasswordField("Пароль", [
        required, Length(min=6, message="Введите хотя бы 6 символов.")
    ])
    confirm_password = PasswordField("Повторите пароль", [
        required, EqualTo("password", message="Пароли не совпадают.")
    ])
    age = IntegerField("Возраст", [
        required, NumberRange(min=1, max=120, message="Укажите возраст от 1 до 120 лет.")
    ])
    submit = SubmitField("Зарегистрироваться")


@app.route("/", methods=["GET", "POST"])
def register():
    form = RegistrationForm()
    return render_template("register.html", form=form, success=form.validate_on_submit())


if __name__ == "__main__":
    app.run()
