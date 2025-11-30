from app.models.response_models import UserResponse, AddressResponse

def create_user_service(data):
    user_id = 101  # Normally from DB

    address_resp = AddressResponse(
        city=data.address.city,
        pincode=data.address.pincode
    )

    return UserResponse(
        id=user_id,
        name=data.name,
        message="User created successfully!",
        address=address_resp
    )
