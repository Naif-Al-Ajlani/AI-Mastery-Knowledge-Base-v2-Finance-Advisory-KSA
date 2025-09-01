from fastapi import APIRouter, Depends, Body, HTTPException
from typing import List
from ..models import Consent, AuditEvent, DSRRequest, KBExport
from ..security import verify_api_key, require_purposes
from ..storage import consent_add, consents_all, audits_add, dsr_add, dsr_all, kb_export

router = APIRouter(prefix="/privacy", tags=["privacy"])

@router.post("/consents", response_model=Consent)
def create_consent(c: Consent, _api_key: str = Depends(verify_api_key)):
    require_purposes(c.purposes)
    consent_add(c)
    audits_add(AuditEvent(actor=_api_key, action="consent.create", purposes=["consent"], resource_ids=[], subject_id=c.subject_id))
    return c

@router.get("/consents", response_model=List[Consent])
def list_consents(_api_key: str = Depends(verify_api_key)):
    return consents_all()

@router.post("/audit")
def add_audit(ev: AuditEvent, _api_key: str = Depends(verify_api_key)):
    require_purposes(ev.purposes or [])
    audits_add(ev)
    return {"ok": True}

@router.post("/dsr", response_model=DSRRequest)
def create_dsr(req: DSRRequest, _api_key: str = Depends(verify_api_key)):
    if req.kind not in ("export","delete"):
        raise HTTPException(400, "kind must be export or delete")
    dsr_add(req)
    audits_add(AuditEvent(actor=_api_key, action=f"dsr.{req.kind}", purposes=["dsr"], resource_ids=[], subject_id=req.subject_id))
    return req

@router.post("/dsr/export", response_model=KBExport)
def dsr_export(subject_id: str = Body(..., embed=True), _api_key: str = Depends(verify_api_key)):
    audits_add(AuditEvent(actor=_api_key, action="dsr.export.run", purposes=["dsr"], resource_ids=[], subject_id=subject_id))
    return kb_export()

@router.post("/dsr/delete")
def dsr_delete(subject_id: str = Body(..., embed=True), _api_key: str = Depends(verify_api_key)):
    audits_add(AuditEvent(actor=_api_key, action="dsr.delete.run", purposes=["dsr"], resource_ids=[], subject_id=subject_id))
    return {"ok": True, "deleted": 0}
