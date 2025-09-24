import unittest
from module_05_processes_and_threads.homework.hw2.remote_execution import run_python_code_in_subproccess

class TestRunPythonCode(unittest.TestCase):
    def test_successful_execution(self):
        code = 'print("test")'
        output, error = run_python_code_in_subproccess(code, timeout=5)
        self.assertIsNone(error)
        self.assertEqual(output, 'test')

    def test_timeout(self):
        code = 'import time; time.sleep(10)'
        output, error = run_python_code_in_subproccess(code, timeout=1)
        self.assertIsNone(output)
        self.assertIn('timed out', error.lower())

    def test_syntax_error(self):
        code = 'print("Hello"'
        output, error = run_python_code_in_subproccess(code, timeout=5)
        self.assertIsNone(output)
        self.assertIsNotNone(error)
        self.assertIn('syntaxerror', error.lower())

    def test_runtime_error(self):
        code = 'raise ValueError("fail")'
        output, error = run_python_code_in_subproccess(code, timeout=5)
        self.assertIsNone(output)
        self.assertIn('valueerror', error.lower())

    def test_security_no_shell_injection(self):
        injection_code = 'print("Hi"); import os; os.system("echo hacked")'
        output, error = run_python_code_in_subproccess(injection_code, timeout=5)
        if output:
            self.assertNotIn('hacked', output.lower())
        if error:
            self.assertNotIn('hacked', error.lower())

if __name__ == '__main__':
    unittest.main()
