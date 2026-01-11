import asyncio
import time

from request import Request


LIMIT=10
REFILL_RATE=0.25
class Value:
    def __init__(self,):
        self.timestamp=int(time.time())
        self.count=float(LIMIT)
        self._lock= asyncio.Lock()
    async def is_possible(self)->bool:
        async with self._lock:
            self.add_value()
            if self.count < 1:
                return False
            else:
                self.count-=1
                return True
        
        

    def add_value(self):
        curr=int(time.time())
        self.count+=(curr-self.timestamp)*REFILL_RATE
        self.count=min(self.count,LIMIT)
        self.timestamp=curr

    def __repr__(self):
       return f"Count: {self.count}"

bucket:{str,Value}={}



async def token_bucket(req:Request)->bool:
    id=req.id
    if id not in bucket:
        bucket[id]=Value()
    print(bucket)
    return await bucket[id].is_possible()
    