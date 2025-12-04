from pydantic import BaseModel, Field
from typing import Optional

class OrderRequest(BaseModel):
    item_name: str = Field(..., min_length=2)
    quantity: int = Field(..., ge=1)
    price: float = Field(..., ge=0.01)

class OrderUpdate(BaseModel):
    item_name: Optional[str] = None
    quantity: Optional[int] = None
    price: Optional[float] = None