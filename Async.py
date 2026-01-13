import asyncio
import aiohttp
import time


async def fetch(session, url):
    async with session.get(url) as response:
        data = await response.text()
        print(f"Fetched {url} | Length: {len(data)}")
        return data


async def fetch_all(urls):
    async with aiohttp.ClientSession() as session:
        tasks = []

        for url in urls:
            task = asyncio.create_task(fetch(session, url))
            tasks.append(task)

       
        results = await asyncio.gather(*tasks)
        return results


def process_data(results):
    total = 0
    for data in results:
        total += len(data)
    print("Total characters downloaded:", total)

urls = [
    "https://www.example.com",
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://www.openai.com"
]

start = time.time()

results = asyncio.run(fetch_all(urls))
process_data(results)

end = time.time()
print("Time taken:", end - start)
print("Asynchronous data fetching completed successfully!")
