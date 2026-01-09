from fastapi import FastAPI
from pydantic import BaseModel


practice = FastAPI()

class Item(BaseModel):
    item_name : str
    item_description : str
    price : float

item_list : list[Item] = []
@practice.post("/item/", response_model=list[Item])
async def get_item(item : Item) -> list[Item]:
    item_list.append(item)
    return item_list
