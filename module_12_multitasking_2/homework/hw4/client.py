import threading
import time
import requests
import queue

LOG_FILE = "logs.log"
URL = "http://127.0.0.1:8080/timestamp/"

log_queue = queue.PriorityQueue()


def worker_thread():

    end_time = time.time() + 20

    while time.time() < end_time:
        ts = time.time()
        url = URL + str(ts)

        response = requests.get(url)
        server_date = response.text.strip()

        log_queue.put((ts, f"{ts} {server_date}"))

        time.sleep(1)


def logger_thread():
    with open(LOG_FILE, "w") as f:
        while True:
            ts, line = log_queue.get()
            if line == "STOP":
                break
            f.write(line + "\n")
            f.flush()


def main():
    writer = threading.Thread(target=logger_thread)
    writer.start()

    threads = []
    for i in range(10):
        t = threading.Thread(target=worker_thread)
        threads.append(t)
        t.start()
        time.sleep(1)

    for t in threads:
        t.join()

    log_queue.put((0, "STOP"))
    writer.join()


if __name__ == "__main__":
    main()
