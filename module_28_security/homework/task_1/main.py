from flask import Flask, jsonify, request, Response
from functools import wraps
app = Flask(__name__)


def cors_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if request.method == "OPTIONS":
            response = Response()
        else:
            response: Response = func(*args, **kwargs)

        response.headers["Access-Control-Allow-Origin"] = "https://www.google.com"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "X-My-Fancy-Header, Content-Type"
        return response

    return wrapper


@app.route('/', methods=['GET', 'POST', 'OPTIONS'])
@cors_required
def handler():
    if request.method == "OPTIONS":
        return Response()

    elif request.method == "GET":
        print(request.headers)
        return jsonify({"it's get. Hello": "User"})

    elif request.method == "POST":
        print(request.headers)
        return jsonify({"it's post. Hello": "User"})



if __name__ == '__main__':
    app.run(port=8080, debug=True)
