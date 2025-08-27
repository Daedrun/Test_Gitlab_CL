"""
Реализуйте endpoint /hello-world/<имя>, который возвращает строку «Привет, <имя>. Хорошей пятницы!».
Вместо хорошей пятницы endpoint должен уметь желать хорошего дня недели в целом, на русском языке. ok, i'll do it

Пример запроса, сделанного в субботу:

/hello-world/Саша  →  Привет, Саша. Хорошей субботы!
"""
import sys

from flask import Flask
from datetime import datetime

app = Flask(__name__)


@app.route('/hello-world/<name>')
def hello_world(name):
    """
    Function take username, and meet him
    :weekdays_tuple: tuple with ru-named weekdays
    :return: str
    """
    weekdays_tuple = ("понедельника", "вторника","среды", "четверга", "пятницы", "субботы", "воскресенья")#so, i took tuple, because its size is lover. Is it right choice?

    weekday = datetime.today().weekday()
    day_name = weekdays_tuple[weekday]

    return f"Привет, {name}. Хорошего {day_name}"

if __name__ == '__main__':
    app.run(debug=True)