import unittest
from module_05_processes_and_threads.homework.hw3.block_errors import BlockErrors

class TestBlockErrors(unittest.TestCase):

    def test_error_ignored(self):
        err_types = {ZeroDivisionError}
        try:
            with BlockErrors(err_types):
                a = 1 / 0
        except Exception:
            self.fail("ZeroDivisionError не должен был быть проброшен")

    def test_error_propagated(self):
        err_types = {ZeroDivisionError}
        with self.assertRaises(TypeError):
            with BlockErrors(err_types):
                a = 1 / '0'

    def test_nested_errors_propagation_and_ignore(self):
        outer_err_types = {TypeError}
        try:
            with BlockErrors(outer_err_types):
                inner_err_types = {ZeroDivisionError}
                with BlockErrors(inner_err_types):
                    a = 1 / '0'
        except TypeError:
            self.fail("TypeError должен быть пропущен внешним менеджером")

        self.assertTrue(True)

    def test_subclass_error_ignored(self):
        err_types = {Exception}
        try:
            with BlockErrors(err_types):
                a = 1 / 0
        except Exception:
            self.fail("Подкласс ошибки должен был быть проигнорирован")

if __name__ == '__main__':
    unittest.main()
