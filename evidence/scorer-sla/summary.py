# Compare each answer's reward with our measured answer to the same question, grouped by what the answer was.
import json, sys, collections
ans = {(a['question_hash'][:12], a['miner_id']): a for a in map(json.loads, open('answers.jsonl'))}
sc = {(r['url'], r['who']): r['score'] for r in map(json.loads, open(sys.argv[1]))}
ours = {q: s for (q, m), s in sc.items() if ans[(q, m)]['ours']}
g = collections.defaultdict(list)
for (q, m), s in sc.items():
    a = ans[(q, m)]
    g['ours: measured, matches the hand count' if a['ours'] else a['answer_kind']].append((s, s > ours[q] and not a['ours']))
for k, v in sorted(g.items(), key=lambda kv: -sum(x[0] for x in kv[1]) / len(kv[1])):
    print(f"{k[:58]:58s} n={len(v):3d}  mean reward {sum(x[0] for x in v) / len(v):+.3f}  scored above our answer {sum(x[1] for x in v)}")
