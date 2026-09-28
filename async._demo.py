# import asyncio
# import time


# async def task(name):
#     print(f"{name} started")

#     await asyncio.sleep(2)

#     print(f"{name} finished")


# async def main():

#     start = time.perf_counter()

#     await asyncio.gather(
#         task("Task A"),
#         task("Task B"),
#         task("Task C"),
#     )

#     end = time.perf_counter()

#     print(f"Total time: {end - start:.2f} seconds")


# asyncio.run(main())



import time


def task(name):
    print(f"{name} started")

    time.sleep(2)

    print(f"{name} finished")


start = time.perf_counter()

task("Task A")
task("Task B")
task("Task C")

end = time.perf_counter()

print(f"Total time: {end - start:.2f} seconds")