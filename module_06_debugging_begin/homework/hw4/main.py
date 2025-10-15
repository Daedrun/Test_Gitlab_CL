"""
Ваш коллега, применив JsonAdapter из предыдущей задачи, сохранил логи работы его сайта за сутки
в файле skillbox_json_messages.log. Помогите ему собрать следующие данные:

1. Сколько было сообщений каждого уровня за сутки.
2. В какой час было больше всего логов.
3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
4. Сколько сообщений содержит слово dog.
5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
"""
import subprocess
from typing import Dict
import json


def task1() -> Dict[str, int]:
    """
    1. Сколько было сообщений каждого уровня за сутки.
    @return: словарь вида {уровень: количество}
    """
    level_count = {}
    levels = ["DEBUG", "INFO", "ERROR", "WARNING", "CRITICAL"]
    for level in levels:
        result = subprocess.run(['grep','-c', f'{level}', 'skillbox_json_messages.log'], capture_output=True, text=True).stdout.strip()
        count = int(result.split(':')[-1]) if result else 0
        level_count[level] = count
    return level_count

def task2() -> int:
    """
    2. В какой час было больше всего логов.
    @return: час
    """
    result = subprocess.run(
        ["grep", '-o', '"time": "[0-2][0-9]', 'skillbox_json_messages.log'],
        capture_output=True,
        text=True
    )

    hours = [line.strip()[-2:] for line in result.stdout.splitlines() if len(line.strip()) >= 2]
    return max(hours, key=hours.count)


def task3() -> int:
    """
    3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
    @return: количество логов
    """
    result = subprocess.run(
            ['grep', '-c', '"time": "05:[01][0-9]:'],
            input = subprocess.run(['grep', '"level": "CRITICAL"', 'skillbox_json_messages.log'],capture_output=True,text=True).stdout,
            capture_output = True,
            text = True
        ).stdout.strip()
    return int(result)

def task4() -> int:
    """
    4. Сколько сообщений содержат слово dog.
    @return: количество сообщений
    """
    return int(subprocess.run(['grep', '-c', "dog", 'skillbox_json_messages.log'],capture_output = True).stdout)


def task5() -> str:
    """
    5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
    @return: слово
    """
    word_count = {}
    with open('skillbox_json_messages.log', 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            log = json.loads(line)
            level = log.get("level")
            message = log.get("message", "")

            if level == "WARNING":
                words = message.split()
                for word in words:
                    if word in word_count:
                        word_count[word] += 1
                    else:
                        word_count[word] = 1
    most_common_word = max(word_count, key=word_count.get)
    return most_common_word


if __name__ == '__main__':
    tasks = (task1, task2, task3, task4, task5)
    for i, task_fun in enumerate(tasks, 1):
        task_answer = task_fun()
        print(f'{i}. {task_answer}')
