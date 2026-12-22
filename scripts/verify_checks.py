import json
from pathlib import Path
if not __debug__: raise RuntimeError('Assertions must be enabled')
D=Path(__file__).resolve().parents[1]/'results'
records=[json.loads(x) for x in (D/'workflows.jsonl').read_text('utf8').splitlines()]
tests=json.loads((D/'audit/checks.json').read_text('utf8'))
assert len(tests)==len({x['tag'] for x in tests})==96
for x in tests:
 m,k,u=x['tag'].split('-')
 row=next(t for t in records if t['model']==m and t['task']==k)
 ratio=x.get('passed',0)/x.get('total',1)
 grade=4 if ratio==1 else 3 if ratio>=.75 else 2 if ratio>=.5 else 1 if ratio else 0
 assert all(v['function']==grade for v in row['last' if u=='multi' else 'single'])
print('96 checks matched')
