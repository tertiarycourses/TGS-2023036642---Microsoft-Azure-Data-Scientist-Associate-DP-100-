from pathlib import Path
import json
out=[]
for p in Path('policies').glob('*.txt'):
    out.append({'chunk_id':p.stem+'-001','content':p.read_text(),'source_id':p.stem})
Path('evidence').mkdir(exist_ok=True); Path('evidence/chunks.json').write_text(json.dumps(out,indent=2))
print('chunks',len(out))
