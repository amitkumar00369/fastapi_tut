from pydantic import BaseModel, EmailStr, Field, validator
import re

# Input schema (request body)
class UserRegisterSchema(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8)
    full_name: str
    confirm_password: str

    @validator('password')
    def password_strength(cls, v):
        if not re.search(r'[A-Z]', v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not re.search(r'[a-z]', v):
            raise ValueError('Password must contain at least one lowercase letter')
        if not re.search(r'[0-9]', v):
            raise ValueError('Password must contain at least one digit')
        if not re.search(r'[\W_]', v):
            raise ValueError('Password must contain at least one special character')
        return v

    @validator('confirm_password')
    def passwords_match(cls, v, values):
        if 'password' in values and v != values['password']:
            raise ValueError('Passwords do not match')
        return v


# Output schema (response)
class UserResponseSchema(BaseModel):
    id: int
    username: str
    email: EmailStr
    full_name: str | None = None
    is_active: int
    is_superuser: int

    class Config:
        orm_mode = True   # allows returning SQLAlchemy models directly
class deleteUser(BaseModel):
    id: int