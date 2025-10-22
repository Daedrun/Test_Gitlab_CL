"""
У нас есть кнопочный телефон (например, знаменитая Nokia 3310), и мы хотим,
чтобы пользователь мог проще отправлять СМС. Реализуем своего собственного клавиатурного помощника.

Каждой цифре телефона соответствует набор букв:
* 2 — a, b, c;
* 3 — d, e, f;
* 4 — g, h, i;
* 5 — j, k, l;
* 6 — m, n, o;
* 7 — p, q, r, s;
* 8 — t, u, v;
* 9 — w, x, y, z.

Пользователь нажимает на клавиши, например 22736368, после чего на экране печатается basement.

Напишите функцию my_t9, которая принимает на вход строку, состоящую из цифр 2–9,
и возвращает список слов английского языка, которые можно получить из этой последовательности цифр.
"""
from typing import List
import logging
import os

logger = logging.getLogger("password_checker")

digit_to_letters = {
    '2': 'abc',
    '3': 'def',
    '4': 'ghi',
    '5': 'jkl',
    '6': 'mno',
    '7': 'pqrs',
    '8': 'tuv',
    '9': 'wxyz'
}


def load_english_words() -> set:
    dict_paths = [
        '/usr/share/dict/words',
        '/usr/dict/words'
    ]

    words = set()
    for path in dict_paths:
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                for line in f:
                    word = line.strip().lower()
                    if word.isalpha():
                        words.add(word)
            return words
ENGLISH_WORDS = load_english_words()


def my_t9(input_numbers: str) -> List[str]:

    if not input_numbers or not all(d in digit_to_letters for d in input_numbers):
        logger.exception("Ошибка ввода")
        return []

    def generate_combinations(digits: str) -> List[str]:
        if not digits:
            return ['']
        first = digits[0]
        rest_combinations = generate_combinations(digits[1:])
        result = []
        for letter in digit_to_letters[first]:
            for comb in rest_combinations:
                result.append(letter + comb)
        return result

    candidates = generate_combinations(input_numbers)

    result = [word for word in candidates if word in ENGLISH_WORDS]

    return result


if __name__ == '__main__':
    logging.basicConfig(level=logging.ERROR)
    numbers: str = input()
    words: List[str] = my_t9(numbers)
    print(*words, sep='\n')