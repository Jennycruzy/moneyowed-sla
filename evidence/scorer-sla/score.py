# Score (prompt, answer) pairs like the node's current GENERIC champion 900112:
# MiniCheck-DeBERTa-v3-Large (pinned rev) + lora-v2 attention deltas + two-class head; reward = logit[1] - logit[0].
import json, sys, os, torch
from safetensors import safe_open
from transformers import AutoModelForSequenceClassification, PreTrainedTokenizerFast
torch.set_num_threads(int(os.environ.get('THREADS', '1')))
from huggingface_hub import snapshot_download
SNAP = snapshot_download('lytang/MiniCheck-DeBERTa-v3-Large', revision='2f2d01a54fa022a7ffadb76260e1ea8bc88c82bb')
ADAPTER = os.environ.get('ADAPTER', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'GENERIC-900112.safetensors'))
tok = PreTrainedTokenizerFast(tokenizer_file=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tokenizer.json'), cls_token='[CLS]', sep_token='[SEP]', pad_token='[PAD]', unk_token='[UNK]', mask_token='[MASK]')
model = AutoModelForSequenceClassification.from_pretrained(SNAP, torch_dtype=torch.float32).eval()
f = safe_open(ADAPTER, 'pt'); meta = f.metadata()
scale = float(meta['alpha']) / float(meta['rank'])
targets = json.loads(meta['target_modules'])
name = {'attn.query': 'query_proj', 'attn.key': 'key_proj', 'attn.value': 'value_proj'}
n = 0
for l, layer in enumerate(model.deberta.encoder.layer):
    for t in targets:
        lin = layer.attention.output.dense if t == 'attn.out' else getattr(layer.attention.self, name[t])
        A, B = f.get_tensor(f'lora.{l}.{t}.A').float(), f.get_tensor(f'lora.{l}.{t}.B').float()
        lin.weight.data += (A @ B).T * scale; n += 1
hw = f.get_tensor('head.weight').float()  # [H, 2]
model.classifier.weight.data = hw.T.contiguous(); model.classifier.bias.data = f.get_tensor('head.bias').float()
print('patched', n, 'scale', scale, 'head', tuple(hw.shape), file=sys.stderr)
def render(p, a): return f"### Task:\n{p}\n\n### Answer:\n{a}"
rows = [json.loads(l) for l in open(sys.argv[1])]
out = open(sys.argv[2], 'w')
with torch.no_grad():
    for r in rows:
        enc = tok(render(r['prompt'], r['answer']), truncation=True, max_length=int(meta.get('max_tokens', 512)), return_tensors='pt')
        lg = model(input_ids=enc['input_ids'], attention_mask=enc['attention_mask']).logits[0]
        r2 = {k: r[k] for k in r if k != 'answer'}; r2.update(score=(lg[1] - lg[0]).item(), ntok=enc['input_ids'].shape[1])
        out.write(json.dumps(r2) + '\n'); out.flush(); print(json.dumps(r2)[:160], flush=True)
