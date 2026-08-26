from pathlib import Path
import sys
required=['starter/policies/refund.txt', 'starter/policies/privacy.txt', 'starter/index_schema.json', 'starter/evaluation.jsonl', 'starter/chunk_documents.py', 'starter/retrieve_local.py']
missing=[p for p in required if not Path(p).exists() or Path(p).stat().st_size==0]
if missing:
    print('FAIL missing:',', '.join(missing)); sys.exit(1)
text='\n'.join(Path(p).read_text(errors='ignore') for p in required)
checks=['security_label', 'dimensions']
failed=[c for c in checks if c not in text]
if failed:
    print('FAIL contract tokens:',', '.join(failed)); sys.exit(1)
print('PASS',len(required),'artefacts and',len(checks),'contract tokens verified')
