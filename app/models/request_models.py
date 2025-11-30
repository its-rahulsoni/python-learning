from pydantic import BaseModel

class AddressRequest(BaseModel):
    line1: str
    city: str
    pincode: int

class UserCreateRequest(BaseModel):
    name: str
    age: int
    address: AddressRequest
