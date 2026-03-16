from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    phone: str = Field(min_length=10, max_length=12)
    password: str = Field(min_length=6)