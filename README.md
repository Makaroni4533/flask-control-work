# Контрольная работа по Flask

Учебные примеры по вариантам задания.

| Вариант | Материалы |
|---|---|
| 1. Маршрутизация | [Приложение «Музыка»](variant_1/README.md) |
| 2. Flask Session | [Общие понятия](variant_2/README.md) |
| 3. Flask Forms | [Поля и валидация](variant_3/README.md) |
| 4. Flask SQLAlchemy | [Приложение Todo](variant_4/README.md) |
| 5. HTML-формы | [Пример формы](variant_5/README.md) |

Варианты 1 и 4 содержат самостоятельные приложения. Вариант 5 содержит общий пример HTML-формы. Варианты 2, 3 и 5 выполнены частично. Настройка ключа, защита форм и вход с ограничением доступа не реализованы.

## Запуск

Установите Python 3.10 или новее. Из этой папки выполните:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Перейдите в папку нужного приложения, например:

```powershell
cd variant_1
python app.py
```

Откройте http://127.0.0.1:5000. Для остановки нажмите Ctrl+C. Каждый пример запускается отдельно.

## Проверка

В папках `variant_1`, `variant_4` и `variant_5` есть тесты. Из соответствующей папки выполните `python -m unittest discover -s tests`.
