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

# async def task1():
#     print("Task 1 Started ")
#     await asyncio.sleep(3)
#     print("Task 1 Completed")


# async def task2():
#     print("Task 2 Started")
#     await asyncio.sleep(2)
#     print("Task 2 Completed")
    
# async def main():
#     await asyncio.gather(task1(), task2())
    
# asyncio.run(main())


# async def get_data():
#     print("Fetching data ")
    
#     await asyncio.sleep(2)
    
#     print("Data Received")
    
#     return {"name": "Harsh"}

# async def main():
#     result = await get_data()
#     print(result)
    
# asyncio.run(main())


##Async Await in FastAPI
from fastapi import FastAPI

app = FastAPI()

@app.get("/sync")
def sync_endpoint():
    
    time.sleep(3)
    return {
        "message": "Synchronous response"
    }
    
@app.get("/async")
async def async_endpoint():
    await asyncio.sleep(3)
    
    return {
        "message": "Asynchronous response"
    }

