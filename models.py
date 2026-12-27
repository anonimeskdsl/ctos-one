from datetime import datetime, timezone
from typing import Optional
from sqlmodel import SQLModel, Field

def utcnow():
    return datetime.now(timezone.utc)

class Device(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    platform: str
    owner_label: str
    authorization_confirmed: bool = False
    notes: str = ""
    created_at: datetime = Field(default_factory=utcnow)

class AuditEvent(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    actor: str
    action: str
    resource_type: str
    resource_id: str = ""
    detail: str = ""
    created_at: datetime = Field(default_factory=utcnow)
