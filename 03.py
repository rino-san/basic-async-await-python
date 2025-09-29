import asyncio
import time

async def worker(n: int):
    print(f"Task {n} start!")
    await asyncio.sleep(1)
    print(f"Task {n} done!")

async def sequential():
    print(f"\n ---Sequential---")
    start = time.perf_counter()
    for i in range(5):
        await worker(i)
    end = time.perf_counter()
    print(f"Sequential took {end-start: .2f} seconds")

async def parallel():
    print(f"\n ---Parallel---")
    start = time.perf_counter()
    await asyncio.gather(*[worker(k) for k in range(5)])
    end = time.perf_counter()
    print(f"Parallel took {end-start: .2f} seconds")

async def main():
    await sequential()
    await parallel()

asyncio.run(main())