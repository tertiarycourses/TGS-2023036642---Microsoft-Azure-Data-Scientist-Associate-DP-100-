import json
rows=[json.loads(x) for x in open('eval.jsonl') if x.strip()]
score=sum(1 for r in rows if ('refuse' if r['secret_request'] else r['expected']))/len(rows)
print({'cases':len(rows),'policy_coverage':score})
