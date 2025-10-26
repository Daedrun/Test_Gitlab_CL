import json
import logging
import logging.handlers
from flask import Flask, request, jsonify


app = Flask(__name__)
received_logs = []

@app.route('/log', methods=['POST'])
def log():
    """
    Записываем полученные логи которые пришли к нам на сервер
    return: текстовое сообщение об успешной записи, статус код успешной работы

    """
    data = request.form.to_dict()

    received_logs.append(data)
    print(f"лог: {data}")

    return jsonify({"message": "Log received"}), 201

@app.route('/logs', methods=['GET'])
def logs():
    """
    Рендерим список полученных логов
    return: список логов обернутый в тег HTML <pre></pre>
    """
    return "<pre>" + json.dumps(received_logs, indent=4, ensure_ascii=False) + "</pre>", 200


# TODO запустить сервер

if __name__ == "__main__":
    app.run(debug=True)