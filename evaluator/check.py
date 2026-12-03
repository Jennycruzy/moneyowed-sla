# Checks a pairs file against the pool row rules and drops prompts too close to an earlier kept one (node rejects at 0.85; this uses 0.80).
# usage: python3 evaluator/check.py in.jsonl out.jsonl
# Each line: {"prompt", "chosen", "rejected", "label_kind": "preference_pair", "provenance": {...}}, where chosen and rejected are
# SLA_COMPLIANCE_GENERAL answers written as JSON strings, the chosen one with uptime_pct and compliant. See evaluator/example.jsonl.
import json,difflib,re,unicodedata,sys
src,dst=sys.argv[1],sys.argv[2]
norm=lambda s:re.sub(r'\s+',' ',unicodedata.normalize('NFC',s)).strip()
def answer(s):
  try: a=json.loads(s)
  except (ValueError,TypeError): return None
  return a if isinstance(a,dict) else None
keep=[];dropped=[];bad=[]
for i,line in enumerate(open(src),1):
  if not line.strip(): continue
  try: r=json.loads(line)
  except ValueError: bad.append((i,'not a JSON line')); continue
  if not all(isinstance(r.get(k),str) for k in ('prompt','chosen','rejected')): bad.append((i,'prompt, chosen and rejected must be strings')); continue
  p,c,j=norm(r['prompt']),norm(r['chosen']),norm(r['rejected'])
  if not 16<=len(p)<=16000: bad.append((i,'prompt must be 16 to 16000 characters')); continue
  if not(8<=len(c)<=32000 and 8<=len(j)<=32000): bad.append((i,'each answer must be 8 to 32000 characters')); continue
  if c==j: bad.append((i,'chosen and rejected are the same')); continue
  if len(json.dumps(r).encode())>65536 or '\x00' in json.dumps(r): bad.append((i,'row too large or has a NUL character')); continue
  if r.get('label_kind')!='preference_pair': bad.append((i,'label_kind must be "preference_pair"')); continue
  if not isinstance(r.get('provenance'),dict) or not r['provenance'].get('source_kind'): bad.append((i,'provenance.source_kind is missing')); continue
  ca,ra=answer(r['chosen']),answer(r['rejected'])
  if not ca or 'uptime_pct' not in ca or 'compliant' not in ca: bad.append((i,'chosen must be a JSON answer with uptime_pct and compliant (see evaluator/example.jsonl)')); continue
  if ra is None: bad.append((i,'rejected must be a JSON answer too')); continue
  m=max([difflib.SequenceMatcher(None,p,norm(k['prompt']),autojunk=False).ratio() for k in keep] or [0])
  if m>=0.80: dropped.append((i,round(m,3))); continue
  keep.append(r)
open(dst,'w').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in keep))
print(f"kept {len(keep)}, bad {len(bad)}, dropped as too similar {len(dropped)} {dropped[:8]}")
for i,why in bad[:20]: print(f"  line {i}: {why}")
if keep:
  cl=[len(r['chosen']) for r in keep]; rl=[len(r['rejected']) for r in keep]
  print('chosen longer in',sum(a>b for a,b in zip(cl,rl)),'of',len(keep),'| verdict differs in',sum(json.loads(r['chosen'])['compliant']!=json.loads(r['rejected']).get('compliant') for r in keep))
  print('provenance',{k:sum(r['provenance']['source_kind']==k for r in keep) for k in ('human','computed')})
sys.exit(1 if bad or not keep else 0)
