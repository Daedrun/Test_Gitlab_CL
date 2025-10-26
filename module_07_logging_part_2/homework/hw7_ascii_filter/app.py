import logging.config
import sys
from utils import string_to_operator
from logger_helper import  get_logger
calc_logger = get_logger("calc_logger")

def calc(args):
    calc_logger.info("Arguments: %s", args)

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

    calc_logger.info("Result: %s", result)
    print(f"{num_1} {operator} {num_2} = {result}")


if __name__ == '__main__':
    calc_logger.info("ÎŒØ∏‡°⁄·°€йцукен")
    calc_logger.info("Maybe")
    calc('5+3')