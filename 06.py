import asyncio
import aiohttp

urls = [
    "https://example.com",
    "https://httpbin.org/delay/2",  # 2秒待って返すテストAPI
    "https://httpbin.org/delay/3"
]


async def fetch(session, url):
    async with session.get(url) as response:
        text = await response.text()
        print(f"Fetched {url} with status {response.status}")
        return text[:50]
    

async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in urls]
        results = await asyncio.gather(*tasks)
        print("Results sample: ", results)


asyncio.run(main())