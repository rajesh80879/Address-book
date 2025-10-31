from typing import Optional
from pydantic import BaseModel, Field, validator
from datetime import datetime


class AddressBase(BaseModel):
    name: str = Field(..., min_length=1)
    street: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    latitude: float
    longitude: float

    @validator("latitude")
    def check_lat(cls, v):
        if v < -90 or v > 90:
            raise ValueError("latitude must be between -90 and 90")
        return v

    @validator("longitude")
    def check_lon(cls, v):
        if v < -180 or v > 180:
            raise ValueError("longitude must be between -180 and 180")
        return v


class AddressCreate(AddressBase):
    created_by: Optional[str] = None


class AddressUpdate(BaseModel):
    name: Optional[str] = None
    street: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

    @validator("latitude")
    def check_lat(cls, v):
        if v is None:
            return v
        if v < -90 or v > 90:
            raise ValueError("latitude must be between -90 and 90")
        return v

    @validator("longitude")
    def check_lon(cls, v):
        if v is None:
            return v
        if v < -180 or v > 180:
            raise ValueError("longitude must be between -180 and 180")
        return v


class AddressRead(BaseModel):
    id: str
    name: str
    street: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    latitude: float
    longitude: float
    created_at: datetime
    created_by: Optional[str] = None

    class Config:
        orm_mode = True


class LoginRequest(BaseModel):
    username: str
    password: str
