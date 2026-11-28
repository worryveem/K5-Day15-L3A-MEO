"""Read-only, allowlisted aggregate retrieval; no learner identifiers."""
import json
from pathlib import Path
import re
from tracing import tool

ROOT=Path(__file__).resolve().parents[1]

@tool
def get_snapshot(snapshot_id: str) -> dict:
    """get_snapshot: input allowlisted id; output aggregate candidates. Read-only, no external effect."""
    if not isinstance(snapshot_id,str) or not re.fullmatch(r'(day\d{2}|fixture_[a-z_]+)',snapshot_id):
        return {'error':'unknown_snapshot'}
    p=ROOT/'data/snapshots'/f'{snapshot_id}.json'
    if not p.is_file():return {'error':'unknown_snapshot'}
    return json.loads(p.read_text(encoding='utf-8'))

@tool
def validate_candidates(snapshot: dict) -> dict:
    """validate_candidates: input snapshot; output valid rows/error. Read-only, no external effect."""
    rows=snapshot.get('candidates')
    if not isinstance(rows,list) or len(rows)>30:return {'error':'invalid_data'}
    valid=[];seen=set()
    for r in rows:
        if not isinstance(r,dict):return {'error':'invalid_data'}
        n,w=r.get('n'),r.get('wrong');kc=r.get('kc_code')
        if type(n) is not int or type(w) is not int or n<0 or w<0 or w>n:
            return {'error':'invalid_data'}
        if not isinstance(kc,str) or not re.fullmatch(r'[a-z0-9_]+',kc) or kc in seen:
            return {'error':'invalid_data'}
        seen.add(kc)
        if n>=5:valid.append(dict(kc_code=kc,n=n,wrong=w,rate=w/n,source=r.get('source','')))
    return {'candidates':valid}
