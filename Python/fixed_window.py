import time

from request import Request


curr=0
counter={}
LIMIT=10

def clean_dict():
    now=int(time.time())
    global curr
    if now-curr >= 10:
        counter.clear()
        curr=now
    


def FixedWindow(req:Request):
        clean_dict()
        id=req.id
        if id in counter and counter[id] >= LIMIT:
            print(counter)
            return False
        else:
            if id in counter:
                counter[id]+=1
            else:
                counter[id]=1
            return True