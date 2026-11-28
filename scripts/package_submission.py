"""Only include explicit deliverables; never ship raw course data or secrets."""
import hashlib
import json
from pathlib import Path
import zipfile
ROOT=Path(__file__).resolve().parents[1]
TOP=['.gitattributes','README.md','TEAMS.md','AGENTS.md','canvas.md','spec.md','CHECKPOINTS.md','run.py',
     'requirements.txt','requirements-artifacts.txt','.env.example','demo-slides.pdf']
DIRS=['codebase','eval','cost','traces','scripts','tests','docs','slides','media']

def sources():
    files=[ROOT/n for n in TOP]
    for directory in DIRS:
        files.extend(p for p in (ROOT/directory).rglob('*') if p.is_file() and '__pycache__' not in p.parts
                     and p.suffix not in ('.pyc','.log') and p.name not in ('connect-model.md~','build_docs.py'))
    files.extend((ROOT/'data/snapshots').glob('*.json'))
    files.append(ROOT/'data/DATA_CARD.md')
    files.extend(ROOT/'evidence'/n for n in ['summary.md','hypothesis.md','data-mining.md','protocol.md','stats.json','examples.csv'])
    files.append(ROOT/'reflection/do-minh-hoang.md')
    return sorted(set(files))

def main():
    files=sources()
    for p in files:
        if not p.is_file():raise SystemExit('Missing deliverable: '+str(p))
        rel=p.relative_to(ROOT)
        if p.name=='.env' or 'preclass' in rel.parts or 'training-ops' in rel.parts:raise SystemExit('Unsafe file: '+str(rel))
    folder=ROOT/'dist/submission';folder.mkdir(parents=True,exist_ok=True)
    previous=folder/'MANIFEST.json'
    if previous.is_file():
        old=json.loads(previous.read_text(encoding='utf-8'))
        current={p.relative_to(ROOT).as_posix() for p in files}
        for name in old.keys()-current:
            obsolete=(folder/name).resolve()
            if not obsolete.is_relative_to(folder.resolve()):raise SystemExit('Unsafe stale path: '+name)
            if obsolete.is_file():obsolete.unlink()
    manifest={}
    for src in files:
        rel=src.relative_to(ROOT);dest=folder/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        data=src.read_bytes();dest.write_bytes(data);manifest[rel.as_posix()]=hashlib.sha256(data).hexdigest()
    # A clean .gitignore for the public submission, separate from the original lab workspace.
    ignore='.env\n.env.*\n!.env.example\n.runtime/\n__pycache__/\n*.pyc\ntmp/\ndist/\n*.log\n'
    (folder/'.gitignore').write_text(ignore,encoding='utf-8')
    (folder/'MANIFEST.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    archive=ROOT/'dist/K5-Day15-L3A-MEO-submission.zip'
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for name in list(manifest)+['.gitignore','MANIFEST.json']:z.write(folder/name,name)
    print('Packaged',len(manifest),'files,',archive.stat().st_size,'bytes:',archive)

if __name__=='__main__':main()
