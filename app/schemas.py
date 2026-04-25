from pydantic import BaseModel

class ItemCreate(BaseModel):
    name: str
    quantity: int

class Item(ItemCreate):
    id: int

    class Config:
        from_attributes = True