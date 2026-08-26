import json,re
from pathlib import Path
rows=json.loads(Path('evidence/chunks.json').read_text())
for q in [json.loads(x) for x in open('evaluation.jsonl') if x.strip()]:
    qt=set(re.findall(r'[a-z]+',q['query'].lower()))
    best=max(rows,key=lambda r:len(qt & set(re.findall(r'[a-z]+',r['content'].lower()))))
    print(q['query'],'=>',best['source_id'])
