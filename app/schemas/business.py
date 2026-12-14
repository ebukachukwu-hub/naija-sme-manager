
from pydantic import BaseModel, EmailStr, Field


class BusinessCreate(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=150
    )

    email: EmailStr

    business_type: str = Field(
        min_length=2,
        max_length=100
    )
