from pydantic import BaseModel

class AddressResponse(BaseModel):
    city: str
    pincode: int

class UserResponse(BaseModel):
    id: int
    name: str
    message: str
    address: AddressResponse

# 👉 Notice:
# Response hides unnecessary address fields (like line1).
# This is why response models are gold.