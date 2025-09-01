from typing import Iterable, List

def uniq_norm(words: Iterable[str]) -> List[str]:
    out = []
    seen = set()
    for w in words or []:
        ww = (w or "").strip()
        if not ww: continue
        lw = ww.lower()
        if lw not in seen:
            out.append(ww)
            seen.add(lw)
    return out
