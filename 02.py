import asyncio

async def task1():
    print("Task1 START")
    await asyncio.sleep(2)
    print("Task1 DONE")


async def task2():
    print("Task2 START")
    await asyncio.sleep(1)
    print("Task2 DONE")


async def main():
    await asyncio.gather(task1(), task2())

asyncio.run(main())