import unittest
from freezegun import freeze_time
import datetime
from module_03_ci_culture_beginning.homework.hw4.person import Person



class TestPerson(unittest.TestCase):
    def setUp(self):
        self.pers = Person('test', 2003, 'test 123')

    @freeze_time("2025-01-01")
    def test_get_age(self):
        expected_age = 2025 - 2003
        self.assertEqual(self.pers.get_age(), expected_age)

    def test_get_name(self):
        self.assertEqual(self.pers.get_name(), "test")

    def test_set_name(self):
        self.pers.set_name("Petr")
        self.assertEqual(self.pers.get_name(), "Petr")

    def test_get_address(self):
        self.assertEqual(self.pers.get_address(), "test 123")

    def test_set_address(self):
        # Проверяем, что set_address меняет адрес
        self.pers.set_address("tset 321")
        self.assertEqual(self.pers.get_address(), "tset 321")

    def test_is_homeless(self):
        self.assertFalse(self.pers.is_homeless())

        homeless_person = Person(name="NoName", year_of_birth=2000)
        self.assertTrue(homeless_person.is_homeless())
