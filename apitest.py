import aiohttp
import asyncio
async def fetch_data():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    session = aiohttp.ClientSession()
    response = await session.get(url)
    if response.status == 200:
        data = await response.json()
        print("data fetched")
    else:
        print("Failed to fetch data")
    await response.release()
    await session.close()
asyncio.run(fetch_data())