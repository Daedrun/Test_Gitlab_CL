import unittest
from module_03_ci_culture_beginning.homework.hw3.accounting import app, storage



class TestFinanceApp(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        storage.clear()
        storage.update({
            202308: {"total": 300, 8: 300},
            202309: {"total": 0},
            202310: {},
        })

    def setUp(self):
        self.client = app.test_client()

    # ============= /add/ ===============

    def test_add_endpoint_exists(self):
        response = self.client.get('/add/20230815/100')
        self.assertEqual(response.status_code, 200)

    def test_add_updates_storage(self):
        response = self.client.get('/add/20231110/500')
        self.assertEqual(response.status_code, 200)
        self.assertIn(2023, storage)
        self.assertIn(11, storage[2023])
        self.assertEqual(storage[2023][11], 500)

    def test_add_invalid_date_format_raises(self):
        with self.assertRaises(ValueError):
            self.client.get('/add/23-11-10/100')

    # ========== /calculate/ ===========

    def test_calculate_year_exists(self):
        response = self.client.get('/calculate/202308')
        self.assertEqual(response.status_code, 200)

    def test_calculate_year_with_data(self):
        response = self.client.get('/calculate/202308')
        self.assertEqual(response.data.decode(), str(storage[202308].get("total", 0)))

    def test_calculate_year_no_data_returns_zero(self):
        response = self.client.get('/calculate/202212')
        self.assertEqual(response.data.decode(), "0")

    # ========== /calculate/ ===========

    def test_calculate_month_exists(self):
        response = self.client.get('/calculate/202308/8')
        self.assertEqual(response.status_code, 200)

    def test_calculate_month_with_data(self):
        response = self.client.get('/calculate/202308/8')
        expected = str(storage[202308].get(8, 0))
        self.assertEqual(response.data.decode(), expected)

    def test_calculate_month_no_data_returns_zero(self):
        response = self.client.get('/calculate/202308/9')
        self.assertEqual(response.data.decode(), "0")

    def test_calculate_month_no_year_returns_zero(self):
        response = self.client.get('/calculate/202212/1')
        self.assertEqual(response.data.decode(), "0")

    # ============ storage ==========

    def test_calculate_year_empty_storage(self):
        storage.clear()
        response = self.client.get('/calculate/202308')
        self.assertEqual(response.data.decode(), "0")

    def test_calculate_month_empty_storage(self):
        storage.clear()
        response = self.client.get('/calculate/202308/8')
        self.assertEqual(response.data.decode(), "0")
