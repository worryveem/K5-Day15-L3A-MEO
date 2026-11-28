"""Reproducible aggregation; raw course files never enter the submission zip."""
import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data-dir', type=Path, default=ROOT/'data/preclass')
    args = ap.parse_args()
    def read(name):
        with (args.data_dir/name).open(encoding='utf-8-sig', newline='') as f:
            return list(csv.DictReader(f))
    answers = read('answers.csv')
    events = read('events.csv')
    learners = read('learners.csv')
    valid = [r for r in answers if r['lan_thu']=='1' and
             r['was_correct'] in ('True','False') and r['lesson_id'] and r['kc_code']]
    wrong = [r for r in valid if r['was_correct']=='False']
    groups = collections.defaultdict(list)
    for r in valid:
        groups[(r['lesson_id'],r['kc_code'])].append(r)
    days = collections.defaultdict(list)
    for (lesson,kc),rows in sorted(groups.items()):
        n = len({r['hv'] for r in rows})
        w = len({r['hv'] for r in rows if r['was_correct']=='False'})
        if n<5:
            continue
        day = lesson.split(':')[0].replace('program-','')
        days[day].append(dict(kc_code=kc,n=n,wrong=w,rate=round(w/n,6),
                             answer_rows=len(rows), source=f'AGG:{day}:{kc}'))
    out = ROOT/'data/snapshots';out.mkdir(parents=True,exist_ok=True)
    for day,rows in sorted(days.items()):
        snapshot = dict(id=day,kind='aggregate_real',window='2026-11-05/2026-11-25',
                        source='BTC preclass/answers.csv; scripts/mine_evidence.py',
                        candidates=rows)
        (out/f'{day}.json').write_text(json.dumps(snapshot,ensure_ascii=False,indent=2),encoding='utf-8')
    retry = [r for r in answers if r['lan_thu'].isdigit() and int(r['lan_thu'])>1]
    stats = dict(accounts=len(learners),active_users=len({r['hv'] for r in events if r['hv']}),
                 answer_rows=len(answers),eligible_first_rows=len(valid),wrong_first_rows=len(wrong),
                 wrong_first_rate=round(len(wrong)/len(valid),6),
                 eligible_users=len({r['hv'] for r in valid}),
                 wrong_users=len({r['hv'] for r in wrong}),retry_rows=len(retry),
                 retry_users=len({r['hv'] for r in retry}),
                 chat_rows=sum(r['nguon']=='chat' for r in answers),
                 days=len(days),eligible_kcs=sum(map(len,days.values())),
                 source_sha256={n:hashlib.sha256((args.data_dir/n).read_bytes()).hexdigest()
                                for n in ('answers.csv','events.csv','learners.csv')})
    (ROOT/'evidence/stats.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')
    with (ROOT/'evidence/examples.csv').open('w',encoding='utf-8-sig',newline='') as f:
        keys=['id','nguon','kc_code','lan_thu','was_correct']
        w=csv.DictWriter(f,fieldnames=keys,extrasaction='ignore');w.writeheader()
        w.writerows(sorted(wrong,key=lambda r:r['id'])[:5])
    print(json.dumps(stats,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
