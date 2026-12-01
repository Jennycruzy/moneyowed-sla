# Rebuild the scored pairs from Telegraph itself: every answer is fetched by its signal hash, so nothing here depends on our copies.
# usage: python3 rebuild.py answers.jsonl pairs.jsonl      then: python3 score.py pairs.jsonl scores.jsonl      then: python3 summary.py scores.jsonl
import json, sys, urllib.request
NODE = 'https://devnode.telegraphprotocol.com'
src, dst = sys.argv[1], sys.argv[2]
out = open(dst, 'w')
for line in open(src):
    a = json.loads(line)
    req = urllib.request.Request(f"{NODE}/engine/v1/signal/{a['signal_hash']}", headers={'user-agent': 'curl/8'})
    s = json.load(urllib.request.urlopen(req, timeout=60))
    res = s['result']['execution']['result']
    out.write(json.dumps({'kind': 'sla', 'url': a['question_hash'][:12], 'who': a['miner_id'], 'pi': 0, 'prompt': s['result']['question']['text'], 'answer': json.dumps(res, indent=2)}) + '\n')
    print(a['miner_id'], a['answer_kind'][:40], 'verified' if s.get('verification', {}).get('verified') else 'NOT VERIFIED', flush=True)
