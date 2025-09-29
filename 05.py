import asyncio

async def background_task():
    """定期的にメッセージを出すバックグラウンド処理"""
    while True:
        await asyncio.sleep(2)
        print("Still here!")


async def user_input():
    """ユーザー入力を待つ処理"""
    while True:
        text = await asyncio.to_thread(input, ">>>")
        if text.lower() in {"exit", "quit"}:
            print("Bye!")
            break   
        print(f"You types: {text}")



async def main():
    bg = asyncio.create_task(background_task())
    await user_input()
    bg.cancel()

asyncio.run(main())