from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Item(BaseModel):
    name:str
    price:float
    
items={}

@app.post("/items/")
async def create_item(item: Item):
    item_id =len(items)+1
    items[item_id]=item
    return { 'id':item_id,'item':item}

@app.get("/items/{item_id}")
async def read_item(item_id:int):
    return items.get(item_id, {"error": "Item not found"})

@app.put("/items/{item_id}")
async def update_item(item_id:int, item:Item):
    if item_id in items:
        items[item_id]=item
        return {"id":item_id, "item":item}
    else:
        return {"error": "Item not found"}

@app.delete("/items/{item_id}")
async def delete_item(item_id:int):
    if item_id in items:
        del items[item_id]
        return {"message": "Item deleted"}
    else:
        return {"error": "Item not found"}