"""Write freeze.json: the time and SHA-256 digests of P5's protocol, extraction rules, code and run scripts.
Run once, after the author's approval: python3 run/freeze.py "<note>"."""
import hashlib, json, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ['PROTOCOL.md', 'NOVELTY.md', 'outcomes/EXTRACTION.md', 'outcomes/banc_dn_types.csv',
         *sorted(str(p.relative_to(ROOT)) for p in (ROOT / 'code').glob('*.py')),
         *sorted(str(p.relative_to(ROOT)) for p in (ROOT / 'run').glob('*') if p.is_file())]

out = ROOT / 'freeze.json'
if out.exists():
    sys.exit('freeze.json exists; changes after the freeze go in dated amendments')
rec = {'frozen': time.strftime('%Y-%m-%dT%H:%M:%S%z'),
       'note': sys.argv[1] if len(sys.argv) > 1 else '',
       'files': {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in FILES}}
out.write_text(json.dumps(rec, indent=1) + '\n')
print(json.dumps(rec, indent=1))
