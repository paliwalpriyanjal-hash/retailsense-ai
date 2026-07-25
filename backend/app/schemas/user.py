from pydantic import BaseModel, EmailStr, ConfigDict


class UserCreate(BaseModel):
    """
    Schema for creating a new user.
    """

    full_name: str
    email: EmailStr
    password: str
    role: str = "ADMIN"


class UserResponse(BaseModel):
    """
    Schema returned to the client.
    """

    id: int
    full_name: str
    email: EmailStr
    role: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)