from sqlmodel import Field, SQLModel

class ItemBase(SQLModel):
    name: str
    price: float
    in_stock: bool = True

class Item(ItemBase, table=True):
    id: int | None = Field(default=None, primary_key=True)

class ItemCreate(ItemBase):
    pass

class ItemUpdate(SQLModel):
    name: str | None = None
    price: float | None = None
    in_stock: bool | None = None