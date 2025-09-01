from typing import List, Tuple
import re

CANON_SKILLS = {
    "open banking": ["open banking", "AIS", "PIS"],
    "arabic nlp": ["arabic", "camel", "arabert", "intent", "ner"],
    "recsys": ["recommender", "recommendation"],
    "xai": ["explainable", "shap", "lime", "reason code"],
    "kg": ["knowledge graph", "ontology", "kg"],
    "rag": ["RAG", "retrieval", "vector"],
    "privacy": ["PDPL", "privacy", "consent", "data subject"],
}

CANON_PROJECTS = {
    "eligibility engine": ["eligibility", "rules", "affordability", "reason code"],
    "arabic finance chatbot": ["arabic", "intent", "banking77", "asr"],
    "sdb product kg": ["ontology", "knowledge graph", "product taxonomy"],
}

CANON_EVENTS = {
    "GovJam": ["govjam"],
    "Sandbox": ["sandbox", "regulatory sandbox"],
    "Global AI Summit": ["global ai summit"],
    "Dulani": ["dulani"],
}

def _lower(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip().lower()

def auto_tags(text: str) -> Tuple[List[str], List[str], List[str]]:
    t = _lower(text)
    skills, projects, events = set(), set(), set()
    for k, cues in CANON_SKILLS.items():
        if any(cue.lower() in t for cue in cues): skills.add(k)
    for k, cues in CANON_PROJECTS.items():
        if any(cue.lower() in t for cue in cues): projects.add(k)
    for k, cues in CANON_EVENTS.items():
        if any(cue.lower() in t for cue in cues): events.add(k)
    return sorted(skills), sorted(projects), sorted(events)
