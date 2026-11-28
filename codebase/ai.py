"""The only model transport. Counts come directly from the inference API."""
import json
import os
from pathlib import Path
import urllib.request
from tracing import model_call

ROOT = Path(__file__).resolve().parents[1]
def load_env():
    p=ROOT/'.env'
    if p.exists():
        for line in p.read_text(encoding='utf-8-sig').splitlines():
            if line.strip() and not line.lstrip().startswith('#') and '=' in line:
                k,v=line.split('=',1);os.environ.setdefault(k.strip(),v.strip().strip('"').strip("'"))
load_env()

@model_call
def call_model(system: str, user: str) -> dict:
    provider=os.getenv('MODEL_PROVIDER','fake')
    if provider=='fake':
        return dict(text='{"choice":0,"action":"practice"}',model='fake',tokens_in=0,tokens_out=0)
    if provider!='openai_compatible':
        raise ValueError('Supported MODEL_PROVIDER: fake or openai_compatible')
    name=os.getenv('MODEL_NAME','Qwen2.5-0.5B-Instruct-Q4_K_M')
    body=dict(model=name,messages=[dict(role='system',content=system),dict(role='user',content=user)],
              temperature=0,seed=42,max_tokens=int(os.getenv('MODEL_MAX_TOKENS','120')))
    if os.getenv('MEO_VERSION','v3') in ('v2','v3'):
        body['response_format']={'type':'json_schema','json_schema':{'name':'coach_choice','strict':True,'schema':{
            'type':'object','properties':{'choice':({'type':'integer','enum':[0]} if os.getenv('MEO_VERSION')=='v3' else {'type':'integer','minimum':0,'maximum':30}),
            'action':{'type':'string','enum':['reteach','practice','monitor']}},
            'required':['choice','action'],'additionalProperties':False}}}
    headers={'Content-Type':'application/json'}
    key=os.getenv('API_KEY','')
    if key:headers['Authorization']='Bearer '+key
    req=urllib.request.Request(os.getenv('MODEL_BASE_URL','http://127.0.0.1:8765/v1').rstrip('/')+'/chat/completions',
                               data=json.dumps(body).encode(),headers=headers)
    with urllib.request.urlopen(req,timeout=90) as response:data=json.load(response)
    usage=data['usage']
    for k in ('prompt_tokens','completion_tokens'):
        if type(usage[k]) is not int or usage[k]<0:raise ValueError('Invalid usage.'+k)
    return dict(text=data['choices'][0]['message']['content'],model=name,
                tokens_in=usage['prompt_tokens'],tokens_out=usage['completion_tokens'])
