"""
Напишите эндпоинт, который принимает на вход код на Python (строка)
и тайм-аут в секундах (положительное число не больше 30).
Пользователю возвращается результат работы программы, а если время, отведённое на выполнение кода, истекло,
то процесс завершается, после чего отправляется сообщение о том, что исполнение кода не уложилось в данное время.
"""

from flask import Flask, request, jsonify
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField
from wtforms.validators import DataRequired, NumberRange
import subprocess
import shlex

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret-key'

class CodeForm(FlaskForm):
    code = StringField('code', validators=[DataRequired()])
    timeout = IntegerField('timeout', validators=[DataRequired(), NumberRange(min=1, max=30)])



def run_python_code_in_subproccess(code: str, timeout: int):
    cmd = [
        'prlimit',
        '--nproc=1:1',
        '--memlock=33554432',
        'python3', '-c', code
    ]

    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            shell=False
        )
        stdout, stderr = proc.communicate(timeout=timeout)
        return_code = proc.returncode

    except subprocess.TimeoutExpired:
        proc.kill()
        stdout, stderr = proc.communicate()
        return None, 'Execution timed out'

    except Exception as e:
        return None, f'Execution error: {e}'

    if return_code != 0:
        return None, stderr.strip()

    return stdout.strip(), None


@app.route('/run_code', methods=['POST'])
def run_code():
    form = CodeForm(meta={'csrf': False})

    if not form.validate_on_submit():
        return jsonify({'error': 'Invalid input', 'messages': form.errors}), 400

    code = form.code.data
    timeout = form.timeout.data

    output, error = run_python_code_in_subproccess(code, timeout)

    if error:
        return jsonify({'error': error}), 400
    return jsonify({'output': output})


if __name__ == '__main__':
    app.run(debug=True)