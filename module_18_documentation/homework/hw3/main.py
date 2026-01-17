import operator
from flask import Flask
from flask_jsonrpc import JSONRPC

from werkzeug.exceptions import BadRequest

app = Flask(__name__)
jsonrpc = JSONRPC(app, '/api', enable_web_browsable_api=True)


def validate_numbers(a, b):
    """Проверка входных данных."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise BadRequest(description="Parameters 'a' and 'b' must be numbers")

@jsonrpc.method('calc.add')
def add(a: float, b: float) -> float:
    """
    Пример запроса:

    $ curl -i -X POST -H "Content-Type: application/json; indent=4" \
        -d '{
            "jsonrpc": "2.0",
            "method": "calc.add",
            "params": {"a": 7.8, "b": 5.3},
            "id": "1"
        }' http://localhost:5000/api

    Пример ответа:

    HTTP/1.1 200 OK
    Server: Werkzeug/2.2.2 Python/3.10.6
    Date: Fri, 09 Dec 2022 19:00:09 GMT
    Content-Type: application/json
    Content-Length: 54
    Connection: close

    {
      "id": "1",
      "jsonrpc": "2.0",
      "result": 13.1
    }
    """
    return operator.add(a, b)

@jsonrpc.method('calc.sub')
def sub(a: float, b: float) -> float:
    """
    Вычитание второго числа из первого.

    Пример запроса:
    {
        "jsonrpc": "2.0",
        "method": "calc.sub",
        "params": {"a": 10, "b": 3},
        "id": "2"
    }

    Пример ответа:
    {
      "id": "2",
      "jsonrpc": "2.0",
      "result": 7
    }
    """
    validate_numbers(a, b)
    return operator.sub(a, b)

@jsonrpc.method('calc.mul')
def mul(a: float, b: float) -> float:
    """
    Умножение двух чисел.

    Пример запроса:
    {
        "jsonrpc": "2.0",
        "method": "calc.mul",
        "params": {"a": 4, "b": 2.5},
        "id": "3"
    }

    Пример ответа:
    {
      "id": "3",
      "jsonrpc": "2.0",
      "result": 10
    }
    """
    validate_numbers(a, b)
    return operator.mul(a, b)

@jsonrpc.method('calc.div')
def div(a: float, b: float) -> float:
    """
    Деление первого числа на второе.

    Пример запроса:
    {
        "jsonrpc": "2.0",
        "method": "calc.div",
        "params": {"a": 10, "b": 2},
        "id": "4"
    }

    Пример ответа:
    {
      "id": "4",
      "jsonrpc": "2.0",
      "result": 5
    }

    Ошибка при делении на ноль возвращает HTTP 400.
    """
    validate_numbers(a, b)
    if b == 0:
        raise BadRequest(description="Division by zero is not allowed")
    return operator.truediv(a, b)

if __name__ == '__main__':
    app.run('0.0.0.0', debug=True)
