"""
Реализуйте endpoint, который показывает превью файла, принимая на вход два параметра: SIZE (int) и RELATIVE_PATH —
и возвращая первые SIZE символов файла по указанному в RELATIVE_PATH пути.

Endpoint должен вернуть страницу с двумя строками.
В первой строке будет содержаться информация о файле: его абсолютный путь и размер файла в символах,
а во второй строке — первые SIZE символов из файла:

<abs_path> <result_size><br>
<result_text>

где abs_path — написанный жирным абсолютный путь до файла;
result_text — первые SIZE символов файла;
result_size — длина result_text в символах.

Перенос строки осуществляется с помощью HTML-тега <br>.

Пример:

/head_file/8/docs/simple.txt
/home/user/module_2/docs/simple.txt 8
hello wo

/head_file/12/docs/simple.txt
/home/user/module_2/docs/simple.txt 12
hello world!
"""
import os
from flask import Flask, abort, Response

app = Flask(__name__)


@app.route("/head_file/<int:size>/<path:relative_path>")
def head_file(size, relative_path):
    try:
        abs_path = os.path.abspath(relative_path)

        # Check if the path exists
        if not os.path.isfile(abs_path):
            abort(404, description=f"File not found: {relative_path}")

        # Open the file with UTF-8 encoding and read exactly size characters
        with open(abs_path, 'r', encoding='utf-8') as file:
            text = file.read(size)

        result_size = len(text)
        # The absolute path is displayed in bold with <b> tags
        response_text = f"<b>{abs_path}</b> {result_size}<br>{text}"

        # Return the response with Content-Type set to text/html and UTF-8 charset
        return Response(response_text, content_type='text/html; charset=utf-8')

    except Exception as e:
        # Return HTTP 500 with error description in case of exceptions
        abort(500, description=str(e))


if __name__ == "__main__":
    app.run(debug=True)
