"""Final audit writes only here; research files remain frozen."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
WS=ROOT.parents[1]
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8')
def freeze():
    if (ROOT/'PROTECTED_INPUTS.json').exists():raise ValueError('Do not replace frozen manifest')
    m={};index={}
    for p in sorted(WS.rglob('*')):
        if not p.is_file() or ROOT in p.parents or any(k in p.parts for k in ('__pycache__','.pytest_cache','.git','.venv')):continue
        n=p.relative_to(WS).as_posix();m[n]=sha(p)
        if n.startswith(('chapter3_final/','chapter4/','baseline/')):
            data=p.read_bytes();index[n]=dict(bytes_read=len(data),sha256=m[n])
    dump(ROOT/'PROTECTED_INPUTS.json',m);dump(ROOT/'READING_INDEX.json',index);return len(m)
def protect():
    m=read(ROOT/'PROTECTED_INPUTS.json')
    for n,h in m.items():
        if sha(WS/n)!=h:raise AssertionError('Finalized input changed: '+n)
    return len(m)
if __name__=='__main__':print(freeze())
