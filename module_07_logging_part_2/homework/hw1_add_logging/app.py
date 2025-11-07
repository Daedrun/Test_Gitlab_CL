import logging
import sys
from utils import string_to_operator

calc_logger = logging.getLogger("calc_logger")

def calc(args):
    calc_logger.info("Arguments: ", args)

    num_1 = args[0]
    operator = args[1]
    num_2 = args[2]

    try:
        num_1 = float(num_1)
    except ValueError as e:
        calc_logger.exception("Error while converting number 1")
        calc_logger.exception(e)

    try:
        num_2 = float(num_2)
    except ValueError as e:
        calc_logger.exception("Error while converting number 2")
        calc_logger.exception(e)

    operator_func = string_to_operator(operator)

    result = operator_func(num_1, num_2)

    calc_logger.info("Result: ", result)
    print(f"{num_1} {operator} {num_2} = {result}")


if __name__ == '__main__':
    calc('2+3')
