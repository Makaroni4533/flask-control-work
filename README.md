# Контрольная работа по Flask

Учебные примеры по вариантам задания.

| Вариант | Что находится в папке |
|---|---|
| 1. Маршрутизация | [Приложение «Музыка»](variant_1/README.md) |
| 2. Flask Session | [Теория](variant_2/README.md), приложение не реализовано |
| 3. Flask Forms | [Поля и валидация](variant_3/README.md), приложение не реализовано |
| 4. Flask-SQLAlchemy | [Приложение Todo](variant_4/README.md) |
| 5. HTML-формы | [Пример формы](variant_5/README.md), вход и профиль не реализованы |

## 1. Подготовка

Нужны Python 3.10 или новее и доступ к терминалу. Для скачивания через Git понадобится Git. Можно также скачать ZIP через кнопку **Code → Download ZIP** на странице репозитория и распаковать его.

Если используете Git, откройте терминал и выполните

```text
git clone https://github.com/Makaroni4533/flask-control-work.git
cd flask-control-work
```

Если скачали ZIP, откройте терминал в распакованной папке, где лежат `README.md` и `requirements.txt`.

### Windows, PowerShell

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Если активация не сработала, можно запускать Python из виртуального окружения напрямую. Установите зависимости и подставляйте этот путь вместо `python` в командах ниже.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe variant_1\app.py
```

### macOS или Linux

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 2. Запуск приложений

Команды выполняются из корневой папки репозитория после установки зависимостей. Запускайте по одному приложению. Откройте в браузере http://127.0.0.1:5000. Чтобы остановить сервер, нажмите **Ctrl+C**.

### Вариант 1. Музыка

```text
python variant_1/app.py
```

На главной странице виден плейлист. Откройте трек, нажмите «Прослушать», попробуйте поиск и добавление. Примеры адресов — `/user/Макар`, `/track/1`, `/genre/Джаз`, `/add`.

### Вариант 4. Todo

```text
python variant_4/app.py
```

Откройте http://127.0.0.1:5000/tasks. Добавьте задачу, смените её статус или удалите. При первом запуске база создаётся в `variant_4/instance/todo.db`.

### Вариант 5. HTML-форма

```text
python variant_5/app.py
```

Введите имя и отправьте форму. Появится страница приветствия. Это частичный пример задания.

Варианты 2 и 3 пока содержат только материалы в README, запускать их как приложения нельзя.

### Если порт 5000 занят

Перейдите в папку нужного приложения и укажите другой порт. Например, для Todo

```text
cd variant_4
python -m flask --app app run --port 5001
```

Откройте http://127.0.0.1:5001/tasks. После остановки вернитесь в корень командой `cd ..`.

## 3. Тесты

Из корня репозитория перейдите в папку нужного варианта и запустите тесты.

```text
cd variant_1
python -m unittest discover -s tests
cd ..
```

Для вариантов 4 и 5 замените `variant_1` на `variant_4` или `variant_5`. При успешном завершении появится `OK`.

## 4. Если возникла ошибка

- **python не найден** — проверьте установку Python и команду `python --version`. На macOS и Linux до активации окружения используйте `python3`.
- **No module named flask** — активируйте окружение и повторите установку из корня: `python -m pip install -r requirements.txt`.
- **Адрес не открывается** — проверьте, что сервер продолжает работать в терминале, и используйте адрес, который он вывел.
