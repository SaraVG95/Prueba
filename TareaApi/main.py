from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Item(BaseModel):
    name: str = Field(examples=["Foo"])
    description: str | None = Field(default=None, examples=["A very nice Item"])
    price: float = Field(examples=[35.4])
    tax: float | None = Field(default=None, examples=[3.2])

@app.get("/items/")
def mostrar_items():

@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    lista_items.append{"item_id": item_id, "item": item}
    return item