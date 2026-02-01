import time
from pathlib import Path
import requests
from concurrent.futures import ProcessPoolExecutor

URL = 'https://cataas.com/cat'
OUT_PATH = Path(__file__).parent / 'cats_processes'
OUT_PATH.mkdir(exist_ok=True, parents=True)


def get_cat(idx: int):
    r = requests.get(URL)
    with open(OUT_PATH / f'{idx}.png', 'wb') as f:
        f.write(r.content)


def measure_processes(count: int) -> float:
    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as pool:
        pool.map(get_cat, range(count))
    return time.perf_counter() - start