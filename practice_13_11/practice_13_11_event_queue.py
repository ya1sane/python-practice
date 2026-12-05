import asyncio


# ===== 1. asyncio.Event() =====
print("Завдання 1")

async def waiter(event):
    print("Waiting for the right moment")
    await event.wait()
    print("Here we go!")


async def pre_condition(event):
    await asyncio.sleep(1)  # імітація роботи
    event.set()
    print("All the necessary conditions are met")


async def main_event():
    event = asyncio.Event()
    await asyncio.gather(pre_condition(event), waiter(event))


asyncio.run(main_event())


# ===== 2. asyncio.Queue() =====
print("Завдання 2")

async def producer(queue):
    for i in range(1, 6):
        await queue.put(i)
        print("Produced item " + str(i))
        await asyncio.sleep(0.5)
    await queue.put(None)  # сигнал, що елементів більше не буде


async def consumer(queue):
    while True:
        item = await queue.get()
        if item is None:
            break
        print("Consumed item " + str(item))
        await asyncio.sleep(1)


async def main_queue():
    queue = asyncio.Queue()
    tasks = [asyncio.create_task(producer(queue)), asyncio.create_task(consumer(queue))]
    await asyncio.gather(*tasks)


asyncio.run(main_queue())
