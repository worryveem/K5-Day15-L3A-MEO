"""Verify frozen inputs, original framework, trace consistency and public package."""
import csv
import hashlib
import json
from pathlib import Path
import sys
import zipfile
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'eval'))
import run_eval

def main():
    checks=[]
    lock=json.loads((ROOT/'eval/freeze.json').read_text())
    for name,want in lock['files'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==want, name+' changed after freeze'
    checks.append('Frozen benchmark + metric unchanged')
    original=ROOT/'starter-repo'
    if original.exists():
        for name in ['run.py','codebase/tracing.py','eval/run_eval.py','cost/simulate.py']:
            assert (ROOT/name).read_bytes()==(original/name).read_bytes(),name+' framework modified'
        checks.append('4 protected framework files unchanged')
    for n in (1,2,3):
        data=run_eval.grade(str(ROOT/f'eval/run-{n}.csv'))
        assert isinstance(data,dict),data
        assert not data['trace_mismatch'] and not data['errors'] and not data['odd_pass'],data
        assert data['total']==24
    checks.append('3 scored runs match their immutable output/token traces')
    with (ROOT/'cost/simulate-1.csv').open(encoding='utf-8-sig') as f:sim=list(csv.DictReader(f))
    assert len(sim)>=50 and not any(r['error'] for r in sim)
    assert sum(int(r['tokens_in']) for r in sim)>0
    checks.append('50 real simulation sessions, no runtime errors, nonzero API usage')
    manifest=json.loads((ROOT/'dist/submission/MANIFEST.json').read_text())
    with zipfile.ZipFile(ROOT/'dist/K5-Day15-L3A-MEO-submission.zip') as z:
        names=z.namelist()
        for name in names:
            assert not any(p in Path(name).parts for p in ['preclass','training-ops','.runtime','.git'])
            assert Path(name).name!='.env'
        for name,want in manifest.items():assert hashlib.sha256(z.read(name)).hexdigest()==want,name
    checks.append('Allowlisted zip manifest valid; no raw BTC data, .env, runtime or .git')
    report=dict(checks=checks,limitations=[
        'One-person team per user request; lab requires 3-5; BTC exception not confirmed.',
        'All preparation after CP4; no checkpoint receipt; no on-time metric freeze.',
        '75% result below fixed 80% target; no independent human grading of 5 outputs.',
        'Persona/impact/coach scale estimated; no user trial; videos are timed real-call transcripts.'
    ])
    (ROOT/'tmp').mkdir(exist_ok=True)
    (ROOT/'tmp/verification.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
