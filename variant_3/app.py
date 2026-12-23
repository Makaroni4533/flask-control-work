from secrets import token_hex

from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import EmailField, IntegerField, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange

app = Flask(__name__)

# Flask подписывает cookie сессии этим ключом, а Flask-WTF подписывает им CSRF-токен.
# При перезапуске ключ меняется, поэтому открытую форму нужно обновить.
app.secret_key = token_hex(32)

# Одну и ту же проверку обязательного ввода используем для каждого поля.
required = DataRequired(message="Заполните поле.")


# FlaskForm автоматически добавляет поле csrf_token и связывает его с сессией.
# Это помогает отклонять поддельные отправки формы с чужих сайтов.
class RegistrationForm(FlaskForm):
    username = StringField("Имя", [
        required, Length(min=3, message="Введите хотя бы 3 символа.")
    ])
    email = EmailField("Почта", [required, Email(message="Проверьте адрес почты.")])
    password = PasswordField("Пароль", [
        required, Length(min=6, message="Введите хотя бы 6 символов.")
    ])
    # EqualTo сравнивает повторный ввод со значением поля password.
    confirm_password = PasswordField("Повторите пароль", [
        required, EqualTo("password", message="Пароли не совпадают.")
    ])
    age = IntegerField("Возраст", [
        required, NumberRange(min=1, max=120, message="Укажите возраст от 1 до 120 лет.")
    ])
    submit = SubmitField("Зарегистрироваться")


@app.route("/", methods=["GET", "POST"])
def register():
    # При GET создаём пустую форму, при POST Flask-WTF заполняет её из запроса.
    form = RegistrationForm()

    # При GET результат False, поэтому шаблон показывает форму.
    # При POST проверяем поля, подпись и срок действия токена, а также его
    # соответствие текущей сессии. Без токена проверка тоже вернёт False.
    return render_template("register.html", form=form, success=form.validate_on_submit())


if __name__ == "__main__":
    app.run()
