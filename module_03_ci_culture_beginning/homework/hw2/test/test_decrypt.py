import unittest
from module_03_ci_culture_beginning.homework.hw2.decrypt import decrypt


class TestDecrypt(unittest.TestCase):
    def test_some_case(self):
        cases = {
            0: [("абра-кадабра.", "абра-кадабра")],
            1: [("абраа..-кадабра", "абра-кадабра"), (".", "")],
            2: [("абраа..-.кадабра", "абра-кадабра"), ("абра--..кадабра", "абра-кадабра")],
            3: [("абрау...-кадабра", "абра-кадабра"), ("1..2.3", "23")],
            8: [("абра........", "")],
            7: [("абр......a.", "a")],
            23: [("1.......................", "")]
        }
        for dots, tests in cases.items():
            with self.subTest(dot_count=dots):

                for input_str, expected in tests:
                    result = decrypt(input_str)
                    self.assertEqual(result, expected, msg=f"Failed for input: {input_str} with {dots} dots")