from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    """
    Request schema for user login.
    """
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    """
    Response schema returned after successful login.
    """
    access_token: str
    token_type: str = "bearer"