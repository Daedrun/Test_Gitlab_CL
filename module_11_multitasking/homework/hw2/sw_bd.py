
import sqlite3
import threading
import time
import random
from typing import List

import requests
import logging

logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)
url_base = "https://swapi.dev/api/people/"
conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

used_id = []
lock = threading.Lock()

def rand_count():
    while True:
        count = random.randint(1, 83)
        with lock:
            if count not in used_id:
                used_id.append(count)
                return count

def get_name():
    start: float = time.time()
    data_to_insert = []

    for i in range(20):
        new_id = rand_count()
        url = f"{url_base}{new_id}/"
        try:
            response = requests.get(url).json()
            data_to_insert.append({
                "name": response['name'],
                "birth_year": response['birth_year'],
                "gender": response['gender']
            })
        except Exception as e:
            logger.error(f"Ошибка при обработке id={new_id}: {e}")
            continue

    cursor.executemany(
        "INSERT INTO users (name, birth_year, gender) VALUES (:name, :birth_year, :gender)",
        data_to_insert
    )

    logger.info('Done in {:.4}'.format(time.time() - start))

def get_name_threats():
    start: float = time.time()
    data_to_insert = []
    threads: List[threading.Thread] = []

    def get_person(person_id):
        try:
            url = f"{url_base}{person_id}/"
            response = requests.get(url).json()
            person ={
                "name": response['name'],
                "birth_year": response['birth_year'],
                "gender": response['gender']
            }
            with lock:
                data_to_insert.append(person)

        except Exception as e:
            logger.error(f"Ошибка при обработке id={person_id}: {e}")
            return

    for i in range(20):
        thread = threading.Thread(target=get_person, args= (rand_count(),))
        thread.start()
        threads.append(thread)

    for t in threads:
        t.join()

    cursor.executemany(
        "INSERT INTO users (name, birth_year, gender) VALUES (:name, :birth_year, :gender)",
        data_to_insert
    )

    logger.info('Done in {:.4}'.format(time.time() - start))


get_name_threats()
get_name()
conn.commit()