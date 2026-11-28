import urllib.request,zipfile,json,hashlib
from pathlib import Path
p=Path('.runtime');p.mkdir(exist_ok=True)
assets=[('https://github.com/ggml-org/llama.cpp/releases/download/b12823/llama-b12823-bin-win-cpu-x64.zip','llama.zip','1988ce5b0945f404b19c7dd7778ce64a489983f7ee0f9b0957c016496d380a91'),('https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/qwen2.5-0.5b-instruct-q4_k_m.gguf','qwen2.5-0.5b-instruct-q4_k_m.gguf','74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db')]
for url,name,expected in assets:
 f=p/name
 if not f.exists():
  print('Downloading',name,flush=True)
  with urllib.request.urlopen(url,timeout=120) as r,f.open('wb') as o:
   while chunk:=r.read(1024*1024):o.write(chunk)
 digest=hashlib.sha256(f.read_bytes()).hexdigest()
 if digest!=expected:raise SystemExit('Checksum mismatch; remove incomplete file and retry: '+str(f))
 print(name,f.stat().st_size,digest,flush=True)
 if name.endswith('.zip'):
  with zipfile.ZipFile(f) as z:
   dest=(p/'llama').resolve()
   if any(not (dest/n).resolve().is_relative_to(dest) for n in z.namelist()):raise SystemExit('Unsafe zip path')
   z.extractall(dest)
print('Ready',flush=True)
