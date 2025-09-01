from __future__ import annotations
from typing import List
from pathlib import Path
from filelock import FileLock
import json

from .config import settings
from .models import Resource, Consent, AuditEvent, DSRRequest, KBExport

DATA_DIR = Path(settings.data_dir)
DATA_DIR.mkdir(parents=True, exist_ok=True)

FILES = {
    "kb": DATA_DIR / "kb.json",
    "consents": DATA_DIR / "consents.json",
    "audits": DATA_DIR / "audit.json",
    "dsr": DATA_DIR / "dsr.json",
}

for f in FILES.values():
    if not f.exists():
        f.write_text("[]", encoding="utf-8")

def _load(path: Path):
    with FileLock(str(path) + ".lock"):
        raw = path.read_text(encoding="utf-8")
        return json.loads(raw or "[]")

def _save(path: Path, data):
    with FileLock(str(path) + ".lock"):
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def kb_all() -> List[Resource]:
    return [Resource.model_validate(x) for x in _load(FILES["kb"])]

def kb_save(resources: List[Resource]) -> None:
    _save(FILES["kb"], [r.model_dump() for r in resources])

def kb_upsert(resources: List[Resource]) -> int:
    existing = {r.id: r for r in kb_all()}
    for r in resources:
        existing[r.id] = r
    kb_save(list(existing.values()))
    return len(resources)

def consents_all() -> List[Consent]:
    return [Consent.model_validate(x) for x in _load(FILES["consents"])]

def consent_add(c: Consent) -> None:
    consents = consents_all()
    consents.append(c)
    _save(FILES["consents"], [x.model_dump() for x in consents])

def audits_add(ev: AuditEvent) -> None:
    events = [AuditEvent.model_validate(x) for x in _load(FILES["audits"])]
    events.append(ev)
    _save(FILES["audits"], [x.model_dump() for x in events])

def dsr_all() -> List[DSRRequest]:
    return [DSRRequest.model_validate(x) for x in _load(FILES["dsr"])]

def dsr_add(req: DSRRequest) -> None:
    dsrs = dsr_all()
    dsrs.append(req)
    _save(FILES["dsr"], [x.model_dump() for x in dsrs])

def kb_export() -> KBExport:
    return KBExport(resources=kb_all())
