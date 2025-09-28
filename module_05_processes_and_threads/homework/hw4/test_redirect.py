import unittest
import io
import sys
import traceback
from module_05_processes_and_threads.homework.hw4.redirect import Redirect


class TestRedirect(unittest.TestCase):
    def test_redirect_stdout(self):
        output = io.StringIO()
        with Redirect(stdout=output):
            print("test stdout")
        self.assertEqual(output.getvalue(), "test stdout\n")

    def test_redirect_stderr(self):
        error_output = io.StringIO()
        with Redirect(stderr=error_output):
            print("test stderr", file=sys.stderr)
        self.assertEqual(error_output.getvalue(), "test stderr\n")

    def test_redirect_both(self):
        out = io.StringIO()
        err = io.StringIO()
        with Redirect(stdout=out, stderr=err):
            print("test both stdout")
            print("test both stderr", file=sys.stderr)
        self.assertEqual(out.getvalue(), "test both stdout\n")
        self.assertEqual(err.getvalue(), "test both stderr\n")

    def test_exception_redirects_to_stderr(self):
        err = io.StringIO()
        try:
            with Redirect(stderr=err):
                raise ValueError("error in block")
        except Exception:
            self.fail("Exception should have been handled by Redirect")

    def test_stdout_restored(self):
        old_stdout = sys.stdout
        out = io.StringIO()
        with Redirect(stdout=out):
            pass
        self.assertIs(sys.stdout, old_stdout)

    def test_stderr_restored(self):
        old_stderr = sys.stderr
        err = io.StringIO()
        with Redirect(stderr=err):
            pass
        self.assertIs(sys.stderr, old_stderr)

if __name__ == '__main__':
    unittest.main()
    # with open('test_results.txt', 'a') as test_file_stream:
    #     runner = unittest.TextTestRunner(stream=test_file_stream)
    #     unittest.main(testRunner=runner)
