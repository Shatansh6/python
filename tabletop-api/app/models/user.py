from pydantic import BaseModel, EmailStr, Field
from datetime import datetime


class User(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str = "customer"

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)