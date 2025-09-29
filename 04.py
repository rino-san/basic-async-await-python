import asyncio


async def fetch_data(n):
    await asyncio.sleep(n)
    return f"data from {n}"


async def main():
    result_list = await asyncio.gather(
        fetch_data(1), fetch_data(2),fetch_data(3)
    )
    print(result_list)

asyncio.run(main())