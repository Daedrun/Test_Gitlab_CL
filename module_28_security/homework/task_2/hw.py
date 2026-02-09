from flask import Flask, Response, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>CSP Demo</title>
</head>
<body>
    {user_input}
</body>
</html>
"""


@app.route("/", methods=["GET"])
def index():
    user_input = request.args.get("input", "")

    html = HTML.format(user_input=user_input)

    response = Response(html, mimetype="text/html")

    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self'; "
    )

    return response


if __name__ == "__main__":
    app.run(port=8080, debug=True)
