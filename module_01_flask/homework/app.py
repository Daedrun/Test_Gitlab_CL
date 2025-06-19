import datetime
import random
import os
import re
from flask import Flask

cats = ["корниш-рекс", "русская голубая", "шотландская вислоухая", "мейн-кун", 'манчкин']
cars = ["Chevrolet", "Renault", "Ford", "Lada"]
app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE = os.path.join(BASE_DIR, 'war_and_peace.txt')

words = []

def load_words():
    global words
    if not words:
        try:
            with open(BOOK_FILE, 'r', encoding='utf-8') as f:
                text = f.read().lower()
                words.extend(re.findall(r'\b[а-яё]+\b', text))
        except FileNotFoundError:
            words.extend(['война', 'мир', 'толстой', 'книга', 'слово', 'текст'])

load_words()

def get_random_word():
    if not words:
        load_words()
    return random.choice(words)


@app.route('/hello_world')
def hello_world_function():
    return 'Привет, мир!'


@app.route('/cars')
def cars_function():
    return ", ".join(cars)


@app.route('/cats')
def cats_function():
    return random.choice(cats)


@app.route('/get_time/now')
def time_now_function():
    now = datetime.datetime.utcnow()
    return f'Точное время: {now}'


@app.route('/get_time/future')
def time_future_function():
    now = datetime.datetime.now()
    one_hour = datetime.timedelta(hours=1)
    future_time = now + one_hour
    current_time_after_hour = future_time.strftime('%Y-%m-%d %H:%M:%S')  # переменная для форматирования
    return f'Точное время через час будет {current_time_after_hour}'


@app.route('/get_random_word')
def random_word():
    word = get_random_word()
    return word


@app.route('/counter')
def counter():
    counter.visits += 1
    return str(counter.visits)

counter.visits = 0

if __name__ == '__main__':
    app.run(debug=True)
