import asyncio
from pathlib import Path
import time

import aiohttp
import aiofiles

URL = 'https://cataas.com/cat'

OUT_PATH = Path(__file__).parent / 'cats'
OUT_PATH.mkdir(exist_ok=True, parents=True)
OUT_PATH = OUT_PATH.absolute()

async def get_cat(client: aiohttp.ClientSession, idx: int) -> bytes:
    async with client.get(URL) as response:
        print(response.status)
        result = await response.read()
        await write_to_disk(result, idx)


async def write_to_disk(content: bytes, id: int):
    file_path = "{}/{}.png".format(OUT_PATH, id)
    async with aiofiles.open(file_path, mode='wb') as f:
        await f.write(content)


async def get_all_cats(count: int):

    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(15)) as client:
        tasks = [get_cat(client, i) for i in range(count)]
        return await asyncio.gather(*tasks)


def measure_async(count: int) -> float:
    start = time.perf_counter()
    asyncio.run(get_all_cats(count))
    return time.perf_counter() - start
