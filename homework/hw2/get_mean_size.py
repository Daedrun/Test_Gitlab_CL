"""
Удобно направлять результат выполнения команды напрямую в программу с помощью конвейера (pipe):

$ ls -l | python3 get_mean_size.py

Напишите функцию get_mean_size, которая на вход принимает результат выполнения команды ls -l,
а возвращает средний размер файла в каталоге.
"""

import sys


def get_mean_size(ls_output: str) -> float:
    """
        Take list of lines и and return mid count
        if there no files, or program can't get their size, returns 0
        :total_size: size counter
        """
    total_size = 0
    count = 0

    lines = ls_output.splitlines()[1:] # take lines from the string
    for line in lines:
        columns = line.split()
        if len(columns) < 5:
            # wrong format
            continue
        size_str = columns[4]
        try:
            size = int(size_str)
            total_size += size
            count += 1
        except ValueError:
            # can't convert size
            continue

    if count == 0:
        return 0
    return total_size // count


if __name__ == '__main__':
    data: str = sys.stdin.read()
    mean_size: float = get_mean_size(data)
    print(mean_size)
