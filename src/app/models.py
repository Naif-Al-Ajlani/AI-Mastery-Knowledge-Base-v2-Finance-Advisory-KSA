from pydantic import BaseModel, HttpUrl, Field
from typing import List, Optional, Literal
from datetime import datetime
import uuid

def _id() -> str:
    return uuid.uuid4().hex

class Resource(BaseModel):
    id: str = Field(default_factory=_id)
    category: str
    subcategory: Optional[str] = None
    resource: str
    type: str
    url: HttpUrl
    why: str
    start_this_week: Optional[str] = None
    plan_30_60_90: Optional[str] = None
    skills: List[str] = []
    projects: List[str] = []
    events: List[str] = []
    recall_tags: List[str] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class KBPayload(BaseModel):
    resources: List[Resource]

class QueryParams(BaseModel):
    q: Optional[str] = None
    skills: List[str] = []
    projects: List[str] = []
    events: List[str] = []

class Consent(BaseModel):
    id: str = Field(default_factory=_id)
    subject_id: str
    lawful_basis: Literal["consent","contract","legal_obligation","public_task","legitimate_interest"] = "consent"
    purposes: List[str] = []
    granted_at: datetime = Field(default_factory=datetime.utcnow)
    revoked_at: Optional[datetime] = None

class AuditEvent(BaseModel):
    id: str = Field(default_factory=_id)
    actor: str
    action: str
    purposes: List[str] = []
    resource_ids: List[str] = []
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    subject_id: Optional[str] = None

class DSRRequest(BaseModel):
    id: str = Field(default_factory=_id)
    subject_id: str
    kind: Literal["export","delete"]
    created_at: datetime = Field(default_factory=datetime.utcnow)
    status: Literal["received","processing","completed","rejected"] = "received"

class KBExport(BaseModel):
    resources: List[Resource]
