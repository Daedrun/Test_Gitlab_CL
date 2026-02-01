import asyncio
import logging
from urllib.parse import urljoin, urlparse
from pathlib import Path

import aiohttp
import aiofiles
from bs4 import BeautifulSoup

logging.basicConfig(
    level=logging.INFO,
)
logger = logging.getLogger("crawler")
DEFAULT_DEPTH = 3
CONCURRENCY = 10
OUTPUT_FILE = Path("links.txt")


class AsyncCrawler:
    def __init__(self, start_urls: list[str], max_depth: int = DEFAULT_DEPTH):
        self.start_urls = start_urls
        self.max_depth = max_depth
        self.visited: set[str] = set()
        self.semaphore = asyncio.Semaphore(CONCURRENCY)

    async def fetch(self, session: aiohttp.ClientSession, url: str) -> str | None:
        async with self.semaphore:
            try:
                async with session.get(url, timeout=10) as response:
                    if response.content_type != "text/html":
                        return None
                    return await response.text()
            except Exception:
                return None

    def extract_external_links(self, base_url: str, html: str) -> set[str]:
        soup = BeautifulSoup(html, "html.parser")
        base_domain = urlparse(base_url).netloc

        links = set()
        for tag in soup.find_all("a", href=True):
            absolute = urljoin(base_url, tag["href"])
            parsed = urlparse(absolute)

            if parsed.scheme in {"http", "https"} and parsed.netloc != base_domain:
                links.add(absolute)

        return links

    async def crawl_level(
        self,
        session: aiohttp.ClientSession,
        urls: set[str],
        depth: int,
    ) -> set[str]:
        if depth == 0:
            return set()

        tasks = []
        for url in urls:
            if url not in self.visited:
                logger.info(f"crawling {url}")
                self.visited.add(url)
                tasks.append(self.process_url(session, url))

        results = await asyncio.gather(*tasks)
        next_level = set().union(*results)
        return next_level

    async def process_url(self, session: aiohttp.ClientSession, url: str) -> set[str]:
        html = await self.fetch(session, url)
        if not html:
            return set()
        return self.extract_external_links(url, html)

    async def run(self):
        current_level = set(self.start_urls)

        async with aiohttp.ClientSession(
            headers={"User-Agent": "AsyncCrawler/1.0"}
        ) as session:
            for depth in range(self.max_depth):
                logger.info(f'depth {depth}')
                current_level = await self.crawl_level(
                    session, current_level, self.max_depth - depth
                )
        await self.save_results()

    async def save_results(self):
        async with aiofiles.open(OUTPUT_FILE, "w") as f:
            for url in sorted(self.visited):
                await f.write(url + "\n")


def main():
    start_urls = [
        "https://yandex.com.am/weather/?lat=55.75581741&lon=37.61764526"
    ]

    crawler = AsyncCrawler(start_urls, max_depth=3)
    asyncio.run(crawler.run())


if __name__ == "__main__":
    main()
