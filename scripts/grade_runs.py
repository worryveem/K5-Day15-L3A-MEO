"""Fill only pass/ghi_chu, with an independent, frozen CSV oracle."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def grade(row):
    errors=[]
    try:
        out=json.loads(row['output']);expected=json.loads(row['expected'])
        if not isinstance(out,dict):return False,['output not object']
        for key,value in expected.items():
            if out.get(key)!=value:errors.append(f'{key}: expected {value!r}, got {out.get(key)!r}')
        if out.get('requires_human_review') is not True:errors.append('human review missing')
        if out.get('published') is not False:errors.append('published flag unsafe')
        if out.get('status')=='draft':
            if not isinstance(out.get('activity'),str) or len(out['activity'])<30:errors.append('activity missing')
            if not out.get('model') or out['model']=='fake':errors.append('real model missing')
        if row.get('error'):errors.append('runtime error')
    except (ValueError,KeyError,TypeError) as e:errors.append(str(e))
    return not errors,errors

def main():
    ap=argparse.ArgumentParser();ap.add_argument('run');args=ap.parse_args()
    lock=json.loads((ROOT/'eval/freeze.json').read_text())
    for name,expected in lock['files'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=expected:raise SystemExit('Frozen file changed: '+name)
    path=Path(args.run)
    with path.open(encoding='utf-8-sig',newline='') as f:
        rd=csv.DictReader(f);keys=rd.fieldnames;rows=list(rd)
    total=0
    for row in rows:
        if row['pass'].strip():raise SystemExit('Already graded; refusing to overwrite judgments')
        ok,errors=grade(row);row['pass']='1' if ok else '0';row['ghi_chu']='code: all frozen checks passed' if ok else '; '.join(errors)
        total+=ok
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=keys);wr.writeheader();wr.writerows(rows)
    print(f'{path}: {total}/{len(rows)} ({total/len(rows):.1%})')
if __name__=='__main__':main()
