from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from uuid import uuid4
from datetime import datetime


class BaseModel(SQLModel):
    id: Optional[str] = Field(
        default_factory=lambda: str(uuid4()), primary_key=True, index=True
    )
    created_at: datetime = Field(default_factory=datetime.utcnow)


# ------------------ USER MODEL ------------------
class User(BaseModel, table=True):
    __tablename__ = "users"
    username: str = Field(index=True, unique=True)
    email: Optional[str] = Field(unique=True)
    hashed_password: str

    addresses: List["Address"] = Relationship(back_populates="owner")


# ------------------ ADDRESS MODEL ------------------
class Address(BaseModel, table=True):
    __tablename__ = "addresses"
    name: str
    street: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    latitude: float
    longitude: float

    user_id: Optional[str] = Field(default=None, foreign_key="users.id")
    owner: Optional[User] = Relationship(back_populates="addresses")
