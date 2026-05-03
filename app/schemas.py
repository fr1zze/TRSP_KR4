
from pydantic import BaseModel, constr

class ProductCreate(BaseModel):
    name: constr(min_length=3)
    description: constr(min_length=3)

class ProductOut(ProductCreate):
    id: int

    class Config:
        from_attributes = True
