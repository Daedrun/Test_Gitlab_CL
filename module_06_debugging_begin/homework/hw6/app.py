"""
Заменим сообщение "The requested URL was not found on the server" на что-то более информативное.
Например, выведем список всех доступных страниц с возможностью перехода по ним.

Создайте Flask Error Handler, который при отсутствии запрашиваемой страницы будет выводить
список всех доступных страниц на сайте с возможностью перехода на них.
"""

from flask import Flask, url_for, render_template_string

app = Flask(__name__)


@app.route('/dogs')
def dogs():
    return 'Страница с пёсиками'


@app.route('/cats')
def cats():
    return 'Страница с котиками'


@app.route('/cats/<int:cat_id>')
def cat_page(cat_id: int):
    return f'Страница с котиком {cat_id}'


@app.route('/index')
def index():
    return 'Главная страница'

@app.errorhandler(404)
def page_not_found(e):
    links = []
    for rule in app.url_map.iter_rules():

        if "GET" in rule.methods and len(rule.arguments) == 0:
            url = url_for(rule.endpoint)
            links.append(f'<li><a href="{url}">{url}</a></li>')

    html = f"""
    <h1>Страница не найдена (404)</h1>
    <p>Вот список доступных страниц:</p>
    <ul>
        {''.join(links)}
    </ul>
    """ #открыл для себя такой метод передачи почти прямого html кода. Это прикольно. Буду почаще так тыкаться
    return render_template_string(html), 404

if __name__ == '__main__':
    app.run(debug=True)
