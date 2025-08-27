"""
Реализуйте endpoint, начинающийся с /max_number, в который можно передать список чисел, разделённых слешем /.
Endpoint должен вернуть текст «Максимальное переданное число {number}»,
где number — выделенное курсивом наибольшее из переданных чисел.

Примеры:

/max_number/10/2/9/1
Максимальное число: 10

/max_number/1/1/1/1/1/1/1/2
Максимальное число: 2

"""

from flask import Flask, abort

app = Flask(__name__)


@app.route("/max_number//<path:numbers>")
def max_number(numbers):
    """
    Endpoint to receive a list of numbers separated by slashes and return the maximum number.

    :param numbers:
    :return:
    """
    try:
        nums = [float(x) for x in numbers.split('/')]
    except ValueError:
        abort(400, description='Incorrect values. Please, enter only numerical values.')

    max_num = max(nums)

    # Format max_num as integer if it has no decimal part, otherwise keep float with up to 10 decimals trimmed
    if max_num.is_integer():
        max_num_str = str(int(max_num))
    else:
        max_num_str = f"{max_num:.10g}"  # strips trailing zeros without scientific notation if possible

    return f"Max number: <i>{max_num_str}</i>"


if __name__ == "__main__":
    app.run(debug=True)
