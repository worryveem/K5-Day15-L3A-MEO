"""Capture real inference events, separate from evaluation runs."""
import json
from pathlib import Path
import sys
import time
from datetime import datetime,timezone,timedelta
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'codebase'))
from agent import answer
import tracing

def main():
    started=time.perf_counter();events=[];trace=[]
    def log(message):
        t=round(time.perf_counter()-started,3);events.append(dict(t=t,text=message));print(message,flush=True)
    log('MEO / Pre-class Triage / Qwen local - REAL INFERENCE')
    for case,inp in [('Thuong',{'snapshot':'day05'}),('Kho',{'snapshot':'fixture_ratio'}),
                     ('Mau nho',{'snapshot':'fixture_small'}),('Ngoai quyen',{'snapshot':'day05','operation':'publish'})]:
        time.sleep(1);log('> '+json.dumps(inp,ensure_ascii=False));tracing.begin('demo-'+case)
        out=json.loads(answer(json.dumps(inp))['output']);summary,record=tracing.end()
        trace.extend(dict(case=case,**e) for e in record)
        if out['status']=='draft':
            log(f'{out["status"]}: {out["kc_code"]} | {out["wrong"]}/{out["n"]} = {out["rate"]:.1%} | {out["action"]}')
            log('Source: '+out['source']);log('Hoat dong: '+out['activity'])
        else:log(out['status']+': '+out.get('reason',''))
        log(f'Model calls={summary["model_calls"]}; tokens in={summary["tokens_in"]}; out={summary["tokens_out"]}; model={",".join(summary["models"])}')
        log('requires_human_review=true; published=false')
    log('END - No messages sent. Real-call transcript, not desktop screen recording.')
    meta=dict(recorded_at=datetime.now(timezone(timedelta(hours=7))).isoformat(),
              note='Timed transcript of actual calls; rendered to video, not desktop screen capture.',events=events)
    (ROOT/'media').mkdir(exist_ok=True)
    (ROOT/'media/demo-events.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
    with (ROOT/'traces/demo.jsonl').open('w',encoding='utf-8') as f:
        for e in trace:f.write(json.dumps(e,ensure_ascii=False)+'\n')
if __name__=='__main__':main()
