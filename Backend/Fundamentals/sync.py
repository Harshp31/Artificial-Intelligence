import time 

##Synchronous Programming:- It means tasks execute one after another 

# def task1():
#     print("Task 1 Started")
#     time.sleep(3)
#     print("Task 1 Completed")
    
# def task2():
#     print("Task 2 Started")
#     time.sleep(2)
#     print("Task 2 Completed")

# task1()
# task2()


##Ascynchronous Programming
import asyncio

async def task1():
    print("Task 1 Started ")
    await asyncio.sleep(3)
    print("Task 1 Completed")


async def task2():
    print("Task 2 Started")
    await asyncio.sleep(2)
    print("Task 2 Completed")
    
async def main():
    await asyncio.gather(task1(), task2())
    
asyncio.run(main())