from pydantic import BaseModel, Field
from typing import Optional

class Product(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    name: str
    description: str
    price: float
    quantity: int

    class Config:
        validate_by_name = True  # Updated for Pydantic v2

