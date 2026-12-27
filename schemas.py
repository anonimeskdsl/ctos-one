from pydantic import BaseModel, Field
from typing import Literal

Platform = Literal["android", "ios", "windows", "linux", "macos", "other"]

class DeviceCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    platform: Platform
    owner_label: str = Field(min_length=1, max_length=120)
    authorization_confirmed: bool
    notes: str = Field(default="", max_length=1000)

class DeviceRead(BaseModel):
    id: int
    name: str
    platform: str
    owner_label: str
    authorization_confirmed: bool
    notes: str
