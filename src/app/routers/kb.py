from fastapi import APIRouter, Depends, Query
from typing import List, Optional
from datetime import datetime

from ..models import Resource, KBPayload, KBExport
from ..storage import kb_all, kb_upsert, kb_export
from ..security import verify_api_key
from ..utils import uniq_norm
from ..tagging import auto_tags

router = APIRouter(prefix="/kb", tags=["kb"])

@router.get("/resources", response_model=List[Resource])
def list_resources(
    q: Optional[str] = None,
    skill: List[str] = Query(default=[]),
    project: List[str] = Query(default=[]),
    event: List[str] = Query(default=[]),
    _api_key: str = Depends(verify_api_key),
):
    items = kb_all()

    def match(r: Resource) -> bool:
        if q:
            hay = " ".join([r.category, r.subcategory or "", r.resource, r.why, r.start_this_week or "", r.plan_30_60_90 or ""]).lower()
            if q.lower() not in hay: return False
        if skill:
            want = {s.lower() for s in skill}
            have = {s.lower() for s in r.skills}
            if not want.issubset(have): return False
        if project:
            want = {p.lower() for p in project}
            have = {p.lower() for p in r.projects}
            if not want.issubset(have): return False
        if event:
            want = {e.lower() for e in event}
            have = {e.lower() for e in r.events}
            if not want.issubset(have): return False
        return True

    return [r for r in items if match(r)]

@router.post("/import")
def import_kb(payload: KBPayload, _api_key: str = Depends(verify_api_key)):
    cleaned = []
    for r in payload.resources:
        r.skills = uniq_norm(r.skills)
        r.projects = uniq_norm(r.projects)
        r.events = uniq_norm(r.events)
        r.recall_tags = uniq_norm(r.recall_tags)
        r.updated_at = datetime.utcnow()
        cleaned.append(r)
    count = kb_upsert(cleaned)
    return {"ok": True, "upserted": count}

@router.get("/export", response_model=KBExport)
def export_kb(_api_key: str = Depends(verify_api_key)):
    return kb_export()

@router.post("/autotag", response_model=Resource)
def autotag_resource(r: Resource, _api_key: str = Depends(verify_api_key)):
    text = f"{r.category} {r.subcategory or ''} {r.resource} {r.why} {r.start_this_week or ''} {r.plan_30_60_90 or ''}"
    s, p, e = auto_tags(text)
    r.skills = uniq_norm([*r.skills, *s])
    r.projects = uniq_norm([*r.projects, *p])
    r.events = uniq_norm([*r.events, *e])
    return r
