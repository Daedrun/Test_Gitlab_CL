import os

from flask import Flask, render_template, send_from_directory, abort

root_dir = os.path.dirname(os.path.abspath(__file__))

template_folder = os.path.join(root_dir, "templates")
js_directory = os.path.join(template_folder, "js")
css_directory = os.path.join(template_folder, "css")
images_directory = os.path.join(template_folder, "images")

app = Flask(__name__, static_folder='static', template_folder=template_folder)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/static/<path:path>")
def send_static(path):
    if path.startswith("js/"):
        file_path = path[len("js/"):]
        return send_from_directory(js_directory, file_path)
    elif path.startswith("css/"):
        file_path = path[len("css/"):]
        return send_from_directory(css_directory, file_path)
    elif path.startswith("images/"):
        file_path = path[len("images/"):]
        return send_from_directory(images_directory, file_path)
    else:
        abort(404)


if __name__ == "__main__":
    app.run()
