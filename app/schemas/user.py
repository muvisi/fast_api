# from pydantic import BaseModel, EmailStr, Field

# # -------------------------
# # Request schema for signup
# # -------------------------
# class UserCreate(BaseModel):
#     username: str
#     email: EmailStr
#     password: str = Field(..., max_length=72, description="Password max 72 chars for bcrypt")

# # -------------------------
# # Response schema for users
# # -------------------------
# class UserRead(BaseModel):
#     id: int
#     username: str
#     email: str

#     class Config:
#         orm_mode = True  # allows returning SQLAlchemy models directly

# # -------------------------
# # JWT token response
# # -------------------------
# class Token(BaseModel):
#     access_token: str
#     token_type: str
import uuid

from pydantic import BaseModel, EmailStr, Field, ConfigDict

# -------------------------
# Request schema for signup
# -------------------------
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    # max_length here prevents the "72 byte" bcrypt error before it hits your CRUD
    password: str = Field(..., min_length=8, max_length=72, description="Password max 72 chars for bcrypt")

# -------------------------
# Response schema for users
# -------------------------
class UserRead(BaseModel):
    id: uuid.UUID
    username: str
    email: EmailStr

    # Pydantic v2 style for ORM compatibility
    model_config = ConfigDict(from_attributes=True)

# -------------------------
# JWT token response
# -------------------------
class Token(BaseModel):
    access_token: str
    token_type: str
    


class UserLogin(BaseModel):
    username_or_email: str
    password: str
    
# class LoginResponse(BaseModel):
#     token: Token
#     user: UserRead
class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    id:  uuid.UUID
    username: str
    email: str

    model_config = ConfigDict(from_attributes=True)