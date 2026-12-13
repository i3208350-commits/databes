from fastapi import FastAPI,HTTPException
import data
from model import Ticket
app=FastAPI()

# @app.get("/",status_code=200)
# def tickets():
    # return data.get_all_students()
@app.get("/tickets/summary")
def summary():

    total=data.total()
    print(total)
    open_all=data.open_all()
    print(open_all)
    in_progress=data.in_progress()
    print(in_progress)
    closed=data.closed()
    print(closed)
    x={"total":total, "open":open_all ,"in_progress":in_progress,"closed":closed}
    print(x)
    return x
@app.post("/tickets",status_code=201)
def insert(ticket:Ticket):
   return data.create_student(ticket)

@app.get("/tickets")
def get_all(priority=None, status=None):
    return data.get_all(priority,status)

@app.get("/tickets/{ticket_id}")
def select_id(id:int):
    if data.select_id(id)==None:
        raise HTTPException(status_code=404)
    return data.select_id(id)
    

@app.patch("/tickets/{ticket_id}/status") 
def update(id,status):
    if data.select_id(id)==None:
        raise HTTPException(status_code=404)
    return data.update(id,status)
    
    return data.update(id,status)
@app.delete("/tickets/{ticket_id}",status_code=204)

def delete_student(id:int):
    if data.select_id(id)==None:
        raise HTTPException(status_code=404)
    return data.delete_student(id)



summary()