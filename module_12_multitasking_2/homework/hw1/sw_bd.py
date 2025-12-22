from multiprocessing.pool import ThreadPool
import sqlite3
import time
import random
from multiprocessing import Pool, cpu_count
import requests
import logging

logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)
url_base = "https://swapi.dev/api/people/"
conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

used_id = []

def get_person(person_id):
    try:
        url = f"{url_base}{person_id}/"
        response = requests.get(url).json()
        return {
            "name": response['name'],
            "birth_year": response['birth_year'],
            "gender": response['gender']
        }
    except Exception as e:
        logger.error(f"Ошибка при обработке id={person_id}: {e}")
        return None

def get_name_treading():
    start: float = time.time()

    ids = random.sample(range(1, 84), k=20)



    with ThreadPool(processes=20) as pool:
        results = pool.map(get_person, ids)

    data_to_insert = [p for p in results if p is not None]

    cursor.executemany(
        "INSERT INTO users (name, birth_year, gender) VALUES (:name, :birth_year, :gender)",
        data_to_insert
    )

    conn.commit()
    logger.info('ThreadPool Done in {:.4}'.format(time.time() - start))

def get_name_cpu():
    start: float = time.time()

    ids = random.sample(range(1, 84), k=20)

    with Pool(processes=cpu_count()) as pool:
        results = pool.map(get_person, ids)

    data_to_insert = [p for p in results if p is not None]

    cursor.executemany(
        "INSERT INTO users (name, birth_year, gender) VALUES (:name, :birth_year, :gender)",
        data_to_insert
    )

    conn.commit()
    logger.info('CPU_Pool Done in {:.4}'.format(time.time() - start))


get_name_cpu()
get_name_treading()