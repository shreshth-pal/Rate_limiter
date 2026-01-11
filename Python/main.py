##Generate A main function which hits an endpoint concurrently and gets 429 error

import asyncio
import datetime
import random
import time
from request import Request
from token_bucket import token_bucket






async def task(id):
    for _ in range(50):
        req=Request(id=id,timestamp=int(time.time()))
        await asyncio.sleep(random.randint(1,10)/10)
        if await check_validity(req):
           print("welcome sir")
        else:
            print("You are blocked")
    
async def check_validity(req:Request)-> bool:
    return await token_bucket(req)           
   


async def main():
    await asyncio.gather(
        task(1),
        task(2),
        task(3),
    )


if __name__ == "__main__":
    asyncio.run(main())