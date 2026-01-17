import json
import time
from concurrent.futures import ThreadPoolExecutor
import requests

import logging

logging.basicConfig(level=logging.INFO)

BOOK_NUMBER = 1

def generate_books(n_requests: int) -> list[dict]:
    global BOOK_NUMBER
    books = []
    for _ in range(n_requests):
        books.append({'title': f'Test Book {BOOK_NUMBER}', 'author_id': 1})
        BOOK_NUMBER += 1
    return books

class BookClient:
    URL: str = 'http://0.0.0.0:5000/api/books'
    TIMEOUT: int = 5

    def __init__(self, use_session: bool = True):
        self.session = requests.Session() if use_session else None
        self.use_session = use_session

    def get_all_books(self):
        if self.use_session:
            response = self.session.get(self.URL, timeout=self.TIMEOUT)
        else:
            response = requests.get(self.URL, timeout=self.TIMEOUT)
        return response.json()

    def add_new_book(self, data: dict):
        if self.use_session:
            response = self.session.post(self.URL, json=data, timeout=self.TIMEOUT)
        else:
            response = requests.post(self.URL, json=data, timeout=self.TIMEOUT)

        if response.status_code == 201:
            return response.json()
        else:
            raise ValueError(f'Wrong params. Response message: {response.json()}')

    def add_many_books(self, books: list[dict], use_threads: bool = False, max_workers: int = 10):
        results = []
        if use_threads:
            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                futures = [executor.submit(self.add_new_book, book) for book in books]
                for f in futures:
                    results.append(f.result())
        else:
            for book in books:
                results.append(self.add_new_book(book))
        return results

    def time_many_posts(self, books: list[dict], use_threads: bool = False, max_workers: int = 10):
        start = time.time()
        self.add_many_books(books, use_threads=use_threads, max_workers=max_workers)
        return time.time() - start

    def time_many_gets(self, n: int, use_threads: bool = False, max_workers: int = 10):
        start = time.time()
        if use_threads:
            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                futures = [executor.submit(self.get_all_books) for _ in range(n)]
                for f in futures:
                    f.result()
        else:
            for _ in range(n):
                self.get_all_books()
        return time.time() - start



def run_all_tests(n_requests: int = 10):
    scenarios = [
        {"use_session": False, "use_threads": False, "label": "-S/-T"},
        {"use_session": True, "use_threads": False, "label": "+S/-T"},
        {"use_session": False, "use_threads": True, "label": "-S/+T"},
        {"use_session": True, "use_threads": True, "label": "+S/+T"},
    ]

    print(f"\n=== Timing POST requests for {n_requests} books ===")
    for s in scenarios:
        books_to_send = generate_books(n_requests=n_requests)
        client = BookClient(use_session=s["use_session"])
        t = client.time_many_posts(books_to_send, use_threads=s["use_threads"])
        print(f"{s['label']:7}: {t:.2f} sec")

    print(f"\n=== Timing GET requests for {n_requests} times ===")
    for s in scenarios:
        client = BookClient(use_session=s["use_session"])
        t = client.time_many_gets(n_requests, use_threads=s["use_threads"])
        print(f"{s['label']:7}: {t:.2f} sec")


if __name__ == "__main__":
    run_all_tests(n_requests=10)
    run_all_tests(n_requests=100)
    run_all_tests(n_requests=1000)