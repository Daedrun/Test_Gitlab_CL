import threading
import logging
import random
from queue import PriorityQueue
import time
import itertools

PQ = PriorityQueue()
lock = threading.Lock()
counter = itertools.count()

logging.basicConfig(level=logging.WARNING)
logger: logging.Logger = logging.getLogger(__name__)

class Task:
    def __init__(self, priority: int, name: str, func=None):
        self.priority = priority
        self.name = name
        self.func = func or self.default_func

    def default_func(self):
        duration = random.random()
        time.sleep(duration)
        return duration

    def run(self):
        duration = self.func()
        logger.warning(f">running Task(priority={self.priority}).      sleep({duration})")
        return duration


class Producer(threading.Thread):
    def __init__(self):
        super().__init__()
        logger.warning('Producer: Running')

    def run(self) -> None:
        global PQ
        with lock:
            for i in range(20):
                priority = random.randint(0, 3)
                task = Task(priority=priority, name=f"Task #{i}")
                PQ.put((priority, next(counter), task))
                logger.info(f'add task {i}')
        logger.warning('Producer: Done')


class Consumer (threading.Thread):
    def __init__(self) -> None:
        super().__init__()
        logger.warning('Consumer: Running')

    def run(self) -> None:
        global PQ
        with lock:
            while not PQ.empty():
                _, _, task = PQ.get()
                task.run()
                PQ.task_done()
        logger.warning('Consumer: Done')
def main() -> None:
    producer = Producer()
    consumer = Consumer()


    producer.start()
    producer.join()

    consumer.start()
    consumer.join()

if __name__ == '__main__':
    main()