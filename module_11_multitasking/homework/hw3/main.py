import logging
import random
import threading
from threading import Event
import time
from typing import List

TOTAL_PLACES = 40
TOTAL_TICKETS: int = 10
TOTAL_TICKETS_USED = 10

logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)


class Director(threading.Thread):
    def __init__(self, semaphore: threading.Semaphore, event: Event) -> None:
        super().__init__()
        self.event = event
        self.sem: threading.Semaphore = semaphore
        logger.info('Director started work')

    def run(self) -> None:
        global TOTAL_TICKETS, TOTAL_TICKETS_USED, TOTAL_PLACES

        while TOTAL_TICKETS_USED < TOTAL_PLACES:
            self.event.wait()
            with self.sem:
                if TOTAL_TICKETS <= 4:
                    TOTAL_TICKETS_USED += 6
                    TOTAL_TICKETS += 6
                    self.random_sleep()
                    logger.info(f'Director add 6 tickets. Places left: {TOTAL_PLACES - TOTAL_TICKETS_USED }')
            self.event.clear()

    def random_sleep(self) -> None:
        time.sleep(random.randint(0, 1))


class Seller(threading.Thread):

    def __init__(self, semaphore: threading.Semaphore, event: Event) -> None:
        super().__init__()
        self.sem: threading.Semaphore = semaphore
        self.event = event
        self.tickets_sold: int = 0
        logger.info('Seller started work')

    def run(self) -> None:
        global TOTAL_TICKETS
        is_running: bool = True
        while is_running:
            self.random_sleep()
            with self.sem:
                if TOTAL_TICKETS <= 0:
                    break
                elif TOTAL_TICKETS <= 4:
                    self.event.set()
                self.tickets_sold += 1
                TOTAL_TICKETS -= 1
                logger.info(f'{self.name} sold one;  {TOTAL_TICKETS} left')
        logger.info(f'Seller {self.name} sold {self.tickets_sold} tickets')

    def random_sleep(self) -> None:
        time.sleep(random.randint(0, 1))


def main() -> None:
    semaphore: threading.Semaphore = threading.Semaphore()
    sellers: List[Seller] = []
    event = Event()
    director = Director(semaphore, event)
    director.start()
    for _ in range(4):
        seller = Seller(semaphore, event)
        seller.start()
        sellers.append(seller)


    for seller in sellers:
        seller.join()


if __name__ == '__main__':
    main()
