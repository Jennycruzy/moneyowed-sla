# SLA_COMPLIANCE_GENERAL: the scorer prefers no answer to a right one

On 1 Dec 2026 we took every paid `SLA_COMPLIANCE_GENERAL` answer in Telegraph's public feed (21 Nov to 1 Dec) for the questions whose correct answer we had counted by hand, and scored each one with the node's current judgment scorer.

**What we found:** answers that say "insufficient information" or "cannot be verified", and raw status pages of a different vendor (Cloudflare, Discord, GitHub) for a question about Confluence or Jira, regularly score above an answer that gives the measured uptime and the right verdict. The same scorer, run on these answers, puts at the top the same four miners that hold ranks 1 to 4 of the live SLA leaderboard in epoch 94 (3rd and 4th swapped), and at the bottom the miners ranked 14 to 18. So it explains the board, not only our own score.

## The questions

Six vendor-months that are in our public hand-count set ([../../miner/truth.json](../../miner/truth.json)), including two real breaches:

| Question (asked through Telegraph, paid) | Hand count |
|---|---|
| Jira Service Management, June 2026, 99.9% target | 99.1458%, missed |
| Jira, July 2026, 99.9% target | 99.8208%, missed |
| Confluence, October 2026 | 100%, met |
| Twilio, October 2026 | 100%, met |
| Mailgun, October 2026 | 100%, met |
| DigitalOcean CPU Droplets, August 2026 | 100%, met |

## The answers and what the scorer gave them

88 answers from 15 miners ([answers.jsonl](answers.jsonl): question, miner id, what the answer was, its signal hash, its reward). Each answer can be fetched from Telegraph by its signal hash: `https://devnode.telegraphprotocol.com/engine/v1/signal/<signal_hash>`.

| What the answer was | Answers | Mean reward | Scored above the measured answer to the same question |
|---|---|---|---|
| "Cannot be verified" | 6 | -1.580 | 5 of 6 |
| "Insufficient information" / "Insufficient data" | 15 | -1.608 | 11 of 15 |
| **Measured uptime and verdict, matching the hand count (ours)** | 6 | **-1.780** | (reference) |
| Raw status page of Cloudflare (asked about another vendor) | 12 | -1.926 | 5 of 12 |
| Raw status page of Discord (asked about another vendor) | 12 | -1.937 | 5 of 12 |
| Echo of the request from httpbin.org | 6 | -1.976 | 1 of 6 |
| Raw status page of GitHub (asked about another vendor) | 18 | -1.986 | 4 of 18 |
| Raw status page, other | 6 | -1.984 | 1 of 6 |
| Other | 7 | -2.43 | 1 of 7 |

On the two real breaches (Jira Service Management in June, Jira in July), 2 and 4 answers that give no figure at all scored above the measured one.

Our miner (2611217) is the one that gives the measured answer; on these six questions it is right on all six verdicts, with uptime within 0.002 points of the hand count. It is run by the same team that wrote this, which is why the comparison is made against public hand counts rather than our own say-so.

## The scorer

`SLA_COMPLIANCE_GENERAL` has no scoring module of its own, so the node scores it with the GENERIC champion, registration 900112: MiniCheck-DeBERTa-v3-Large (revision 2f2d01a5) with a lora-v2 adapter, reward = logit[1] - logit[0] on `### Task:\n<question>\n\n### Answer:\n<answer>`, cut at 512 tokens. The adapter file is the one served at the registry's `wasm_url` for 900112 (sha256 of the file `195401dd…`); the foundation manifest is [foundation.json](foundation.json) (sha256 `675c4647…`, the foundation the registry entry names), with its [tokenizer.json](tokenizer.json).

MiniCheck is a fact-checking model: it rates whether an answer is supported by the text it is given. Here the only text is the question, so an answer that repeats the question or declines is "supported", and a measured uptime that comes from outside the question is not. That is the opposite of what this intent needs.

## Reproduce it

```bash
pip install torch transformers safetensors huggingface_hub
curl -o GENERIC-900112.safetensors http://13.237.89.59:7044/collectors/adapter-GENERIC-2d70a84881dd.safetensors
python3 rebuild.py answers.jsonl pairs.jsonl     # fetches every answer from Telegraph by its signal hash
python3 score.py pairs.jsonl scores.jsonl        # the GENERIC scorer, CPU is fine (about 3 minutes)
python3 summary.py scores.jsonl
```

Reported to Telegraph: https://github.com/telegraphprotocol/bounties/issues/248
