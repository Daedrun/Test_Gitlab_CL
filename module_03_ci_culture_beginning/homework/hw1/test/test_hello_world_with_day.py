import unittest
from freezegun import freeze_time
from module_03_ci_culture_beginning.homework.hw1.hello_word_with_day import app


class TestHelloWorldWithDay(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/hello-world/'

    def test_can_get_correct_max_number_in_series_of_two(self):
        username = 'username'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        self.assertTrue(username in response_text)

    def test_all_weekdays(self):
        # Кортеж с датами в формате ГГГГ-ММ-ДД, когда каждая дата соответствует дню недели из GREETINGS
        # 2025-08-18 - понедельник, 19 - вторник, ..., 24 - воскресенье
        test_dates = (
            "2025-08-18", "2025-08-19", "2025-08-20", "2025-08-21",
            "2025-08-22", "2025-08-23", "2025-08-24"
        )
        expected_greetings = (
            'Хорошего понедельника',
            'Хорошего вторника',
            'Хорошей среды',
            'Хорошего четверга',
            'Хорошей пятницы',
            'Хорошей субботы',
            'Хорошего воскресенья'
        )
        username = "testuser"

        for date_str, greeting in zip(test_dates, expected_greetings):
            with freeze_time(date_str):
                response = self.app.get(f'/hello-world/{username}')
                response_text = response.data.decode()
                expected_str = f'Привет, {username}. {greeting}!'
                self.assertIn(expected_str, response_text, msg=f"Failed for date {date_str}")


"""  @freeze_time("2025-08-18")
  def test_day_check(self):
      username = 'username'
      response = self.app.get(self.base_url + username)
      response_text = response.data.decode()
      correct_answer_str = f'Привет, username. Хорошего понедельника!'
      self.assertTrue(correct_answer_str in response_text)

        изначально моё решение было вот таким под каждый отдельный день недели, но совместно с гуглом и нейронкой, удалось найти более лаконичное,
        но награмаждённое решение, из чего возник вопрос : А не должны ли юнит тесты быть простыми и деревянными? Сложные вещи с большим количеством
        переменных проще ломаются и начинают работать не корректно, как в сравнении с новым, умным и прекрасным японским холодильником, который нужно стабильно
        ремонтировать раз в 5 лет и советским чугунным чудищем, который стоит в углу и за счёт своей простоты и веры в партию выполняет свою одну задачу уже третий десяток лет.
        Я понимаю что дело может быть просто в моей неопытности и профи читают подобные строки, как Мизулина списки инагентов,
        но у меня ушла пара минут, чтобы понять механизм работы этого теста и я вполне мог в нём ошибиться и запутаться
        Так что в случае с тестами лучше: понятность и дерево или красота и лаконичность, к которым самим можно писать тесты? 
      """
