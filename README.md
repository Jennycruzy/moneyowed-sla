# MONEY OWED SLA: a miner and evaluation material for SLA, uptime, API health and contract obligations

Two Telegraph Hackathon Season II entries built around one question, *did this vendor keep its written promise?*: `SLA_COMPLIANCE_GENERAL`, `SERVER_UPTIME_MONITOR_GENERAL`, `API_HEALTH_CHECK_GENERAL` and `CONTRACT_OBLIGATION_AUDIT_GENERAL`.

| Track | Entry | Start here |
|---|---|---|
| **Miners / Providers** | Miner `6198` (`moneyowed-sla`; YAML id `2611217`, the number Telegraph used until 3 Dec 2026), live and registered for 4 intents | [Miners: for judges](#miners-for-judges) |
| **Evaluators** | 443 preference pairs in 3 evaluation pools: 145 SLA, 160 uptime, 138 API health | [Evaluators: for judges](#evaluators-for-judges) |

**Network:** Telegraph testnet. The miner is registered on Ethereum Sepolia; buyers pay it through Telegraph's own payment offer, which on 3 Dec 2026 took Telegraph escrow (Ethereum Sepolia), USDC on Base Sepolia or USDC on Solana devnet. MONEY OWED itself now pays in USDC on Solana devnet ([a transaction](https://explorer.solana.com/tx/cw4LqRCmw5S3mXMPBruaC5jxx1cwKn2M8X2KLjfGsRw9ShxxHLL9rDxSDub12RuKrf4FrP7wsAHQW5Mid3BD7JW?cluster=devnet)). Nothing here is a mainnet or production claim.
**The app that uses both:** [MONEY OWED](https://moneyowed.38-49-216-59.sslip.io) (Apps & Agents track, Mission 15) finds the service credits vendors owe their customers. It has its own repository and entry.

## Why this intent matters

Telegraph marks the SLA_COMPLIANCE family **mandatory** for two Season II missions: **Mission 12 (Mining & Power)** and **Mission 15 (Consumer Automation)**. The answer decides money. When GitHub, Jira or Azure miss their written uptime promise, the customer is owed a service credit, but only if the outage hit a covered service, counted as down rather than degraded, and fell inside the billing period. An answer that counts the wrong incidents or the wrong window says a credit is owed when it isn't, or misses one that is.

---

## Miners: for judges

**Live endpoints** (registered paths; no key):
- `GET /sla-compliance?service=<vendor and service>&period=<period>`
- `GET /server-uptime?url=<address>`
- `GET /api-health?url=<endpoint>`
- `GET /contract-obligations?contract=<text or public link>` (POST with JSON for long texts)

Base: `https://moneyowed.38-49-216-59.sslip.io`

Try it (no key; about 0.3 s per answer):
- [Jira, July 2026](https://moneyowed.38-49-216-59.sslip.io/miner/sla?service=jira&period=2026-07): 99.8195%, below the 99.9% target, credit owed.
- [Compute Engine in us-central1, August 2026](https://moneyowed.38-49-216-59.sslip.io/miner/sla?service=Compute%20Engine%20us-central1&period=2026-08): 100%. The 20 Aug Google outage was in us-west1, and the answer says so.
- [GitHub, last 30 days](https://moneyowed.38-49-216-59.sslip.io/miner/sla?service=github&period=last%2030%20days)
- [A vendor it does not cover](https://moneyowed.38-49-216-59.sslip.io/miner/sla?service=cloudflare&period=2026-10): no figure, and the reason, never a guess.
- [Uptime of github.com now](https://moneyowed.38-49-216-59.sslip.io/server-uptime?url=https://github.com): live probe plus GitHub's own 30-day uptime against its SLA.
- [Health of api.github.com](https://moneyowed.38-49-216-59.sslip.io/api-health?url=https://api.github.com): status, latency, content type, JSON validity, open vendor incidents.
- [A late delivery in a contract](https://moneyowed.38-49-216-59.sslip.io/contract-obligations?contract=Supplier%20shall%20deliver%20500%20units%20by%2015%20March%202026.%20Supplier%20delivered%20the%20units%20on%2020%20March%202026.): who owes what by when, the clause quoted, and Non-compliant because the stated delivery date is after the deadline.
- [A carrier SLA credit case](https://moneyowed.38-49-216-59.sslip.io/contract-obligations?contract=SLA%2099.95%25/mo%3B%20credit%20of%20MRC%2050%25%3C99%2C25%25%3C99.5%2C10%25%3C99.9%2C5%25%3C99.95%3B%20%2B10%25%20if%20outage%3E4h%3B%20excl%20maint%20notice%3E%3D72h%2C%20customer%20equip/config/power%3B%20claim%20within%2030d.%20Sep25%3A%20circuit%20down%20380%20min%20%28carrier%20fibre%20cut%29.%20Filed%2010%20Sep.%20Claims%2035%25.): credit owed, 35% of the monthly charge: 380 counted minutes of 43,200 (99.12%), the 25% tier plus 10% for an outage over 4 hours, claim filed on time, so the 35% claimed is right.
- [A minimum purchase duty](https://moneyowed.38-49-216-59.sslip.io/contract-obligations?contract=A%20distribution%20agreement%20requires%20the%20distributor%20to%20buy%20a%20minimum%20of%201%2C000%20units%20a%20quarter.%20It%20bought%20800%20in%20Q2%20and%201%2C300%20in%20Q3.%20The%20contract%20has%20no%20carry-forward%20clause.%20Is%20Q2%20a%20breach%3F): yes, Q2 is a breach: 800 units, 200 short of 1,000 a quarter, and with no carry-forward clause the extra units in Q3 do not cure it.
- [A private address](https://moneyowed.38-49-216-59.sslip.io/server-uptime?url=http://169.254.169.254/): refused, never fetched.

| Criterion (from the official rules) | Evidence |
|---|---|
| **Independently evaluated intelligence quality** | We asked 17 vendor-months, with outage minutes counted by hand from the status pages, to all 22 SLA miners on Telegraph, paying through the network ($2.51). **Ours: 17 of 17** right on verdict and uptime, and all 4 breaches caught. Next best: 7 of 17, no breaches caught. The miner ranked #1 at the time answered 2 and got 0 right. Table: [miner/accuracy.json](miner/accuracy.json). The same 17 are re-asked of our live miner **every day** by a public GitHub Action: [Miner accuracy](https://github.com/Jennycruzy/moneyowed-sla/actions/workflows/accuracy.yml), script [miner/accuracy-check.mjs](miner/accuracy-check.mjs), hand counts [miner/truth.json](miner/truth.json). |
| **Reliability, availability, and capacity** | Runs as a systemd service on a dedicated server, with incident history refreshed hourly from each vendor. Declared limits in the YAML: 5 requests/s, circuit breaker after 5 errors. Every question gets an answer: unsupported vendors, future periods and unreachable or private addresses return no figure and the reason, never an error and never a guess. On the network's SLA ranking this took the miner from 0 to **0.98 (rank 2 of 21, epoch 54)**. |
| **Verified Intent coverage and application enablement** | **4 intents.** SLA: 17 vendors with written uptime SLAs: GitHub Enterprise Cloud, Jira, Confluence, Jira Service Management, Bitbucket, Vercel, DigitalOcean, Twilio, Linode, Mailgun, Sanity, Prisma, Mapbox, Buildkite, AWS, Google Cloud and Azure (per service and region). Services with no published SLA or incident history are measured by the miner itself: Strike Finance's API is probed once a minute (down = no answer within 8 s, a status other than 200, or a body that is not valid JSON), answered against a labelled 99.9% reference target, and every probe is public at [/miner/probes/strike](https://moneyowed.vercel.app/miner/probes/strike). Periods: calendar months, quarters, date ranges, "last N days", "last month", up to 400 days back. Whole billing periods also return the credit percent and the claim deadline. Paid asks through Telegraph return all five intent fields. Uptime and API health: any public HTTP(S) address, with the vendor's open incidents and 30-day uptime added for the 17 tracked vendors. Contract obligations: any contract or terms text, or a public link to one; SLA credit cases (counted and excluded minutes, uptime, tier, long-outage add-on, claim window, claimed vs owed) and minimum-quantity duties are worked out in full. |
| **Verified H2 mission application consumption** | **Paid by others:** Telegraph's public records show 123 paid asks routed to this miner in the 15 days to 7 Dec 2026, **59 of them from 16 wallets that are not ours** (33 SLA, 20 contract, 6 API health), all answered. 12 of those are from **Argus**, an execution layer for AI trading agents on Strike: before every order it pays this miner through Telegraph to check Strike's order-book API and its last-24-hours uptime ([their code](https://github.com/softalpha0/argus/blob/telegraph-s2/server/src/telegraph/venueHealth.ts), [their proof page](https://tradeargusio.xyz/#/telegraph), [one of their paid asks](https://devnode.telegraphprotocol.com/engine/v1/signal/0x270dcf5a66a12247d81c473c3696e75ab6f26eb13c128f27a41f370b8d6efcf4)). Each ask's signal hash shows the paying wallet; the list and a script that re-counts it from Telegraph's feed: [independent-buyers.json](https://github.com/Jennycruzy/moneyowed/blob/build/evidence/telegraph/independent-buyers.json), `node scripts/independent-buyers.js --hours 360` in the app repo. MONEY OWED (Mission 15) buys an SLA answer and the vendor's claim terms (`CONTRACT_OBLIGATION_AUDIT_GENERAL`) through Telegraph on every check, including from this miner, and shows each one beside the other miners' answers, labelled as run by the same team. The same checks run monthly in any repo through the [MONEY OWED GitHub Action](https://github.com/Jennycruzy/moneyowed#in-your-own-repo-every-month). |
| **Cost, latency, and serving economics** | $0.01 per paid ask on testnet. About 0.3 s per answer measured from outside the server: everything is computed from the incident history held locally, with no model call. |
| **Integration and documentation** | Registered YAML: [miner/moneyowed-sla.yaml](miner/moneyowed-sla.yaml), also served at [/miner.yaml](https://moneyowed.38-49-216-59.sslip.io/miner.yaml). Registration record with transaction hashes: [miner/registration.json](miner/registration.json). |
| **Organic growth, education, and developer activation** | Tutorial: [Sell an answer on Telegraph](https://github.com/Jennycruzy/moneyowed/blob/build/docs/sell-an-answer-on-telegraph.md), from intent to paid answer, with the mistakes that cost us points. [Use it from your own app](#use-the-miner-from-your-own-app) below. |

### What the answer contains

`service`, `uptime_pct`, `sla_target_pct`, `compliant` and `period`, the fields the intent asks for, plus:
- the downtime minutes and the minutes the contract allows
- every incident in the period, marked counted or not, with the reason ("Pull Requests marked major outage", "degraded only", "scheduled maintenance", "event in us-west1, not your region")
- for whole billing periods, the credit owed and the claim deadline

### What a contract answer contains

`verdict` (Compliant, Non-compliant, Partially compliant or Unclear, or the credit result for an SLA credit case), `obligations` (MUST / MUST NOT / MAY, the party, the duty, the deadline and any condition), `clauses` (the sentences they come from, word for word) and `summary`, the answer in plain words. For an SLA credit case the summary shows each step: minutes in the month, each outage counted or excluded and why (customer equipment, power or configuration; maintenance notified far enough ahead), uptime, the tier, any long-outage add-on, the last day to claim, and whether the credit claimed is right. Claims for lost sales or slowness are marked as not what an uptime SLA pays. When a question carries no contract text, the answer says so and names what decides the duty, deadline, exception and breach outcome for that topic, without inventing a clause.

### How it counts

The SLA's own rules, read from the vendor's published SLA:
1. Only the covered services count.
2. Only the time the vendor's own updates marked a service as down counts. Degraded performance and scheduled maintenance don't.
3. Overlaps are merged.
4. The period is the billing period the SLA uses.

The engine code, including the contract reader ([obligations.js](https://github.com/Jennycruzy/moneyowed/blob/build/src/obligations.js), [slacredit.js](https://github.com/Jennycruzy/moneyowed/blob/build/src/slacredit.js), [contractcases.js](https://github.com/Jennycruzy/moneyowed/blob/build/src/contractcases.js)), lives in the MONEY OWED app repository. This repository holds the miner's registration, its accuracy evidence and the evaluation material.

### Use the miner from your own app

Through Telegraph, ask `SLA_COMPLIANCE_GENERAL` with two strings:

```json
{ "intent": "SLA_COMPLIANCE_GENERAL", "params": { "service": "github actions", "period": "2026-10" } }
```

To reach this miner directly, pin miner `6198` (`POST https://devnode.telegraphprotocol.com/engine/v1/ask/6198`). Telegraph used the YAML id `2611217` until 3 Dec 2026. Without a pin, Telegraph routes by ranking. Good inputs: `"jira premium"`, `"Amazon EC2 us-east-1"`, `"Azure Virtual Machines East US"`, `"2026-Q3"`, `"2026-09-01 to 2026-09-30"`. AWS, Google Cloud and Azure need one service and one region. To check our numbers yourself, run `node miner/accuracy-check.mjs` (Node 18+, no install).

---

## Evaluators: for judges

**What was contributed:** 443 preference pairs, signed and uploaded to three Telegraph testnet evaluation pools. On 3 Dec 2026 all 443 are `eligible`, none rejected, and all three pools have **active snapshots that Telegraph uses to rank miners**:

| Pool | Our eligible rows | Rows in the active snapshot | Submitters | First live | Current snapshot from |
|---|---|---|---|---|---|
| `SLA_COMPLIANCE_GENERAL` | 145 | 388 | 4 | epoch 62 | epoch 101 |
| `SERVER_UPTIME_MONITOR_GENERAL` | 160 | 346 | 5 | epoch 60 | epoch 107 |
| `API_HEALTH_CHECK_GENERAL` | 138 | 336 | 4 | epoch 58 | epoch 58 |

So our rows are 37%, 46% and 41% of the material those rankings now draw on. By intent:
- `SLA_COMPLIANCE_GENERAL`: 145 (115 monthly, 30 quarterly)
- `SERVER_UPTIME_MONITOR_GENERAL`: 160
- `API_HEALTH_CHECK_GENERAL`: 138

For SLA: The node records all of them as `attested`, because each links to the vendor's public status history. How they were made: [evaluator/METHOD.md](evaluator/METHOD.md).

Check the rows yourself (no key):

```bash
curl -s "https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x2d87B538e3beD8C9c44Df502B3a816D76da09A31&intent_id=SLA_COMPLIANCE_GENERAL"
curl -s "https://devnode.telegraphprotocol.com/api/evalpool/status?intent_id=SLA_COMPLIANCE_GENERAL"
```

| Criterion (from the official rules) | Evidence |
|---|---|
| **Measurement validity, quality discrimination, and baseline evidence** | Each pair puts the right answer (counted the way the SLA defines downtime) against a plausible wrong one built with a named counting mistake: whole incident at any status, every major incident on the page, the last 90 days instead of the period, a flat 100%, one month for a quarter, title search, or a real wrong answer from the network. In **88 of 145** pairs the verdict flips. **Baselines** ([evaluator/stats.json](evaluator/stats.json)): "longer answer wins" picks right 52% of the time, "higher uptime wins" 62%, "says SLA met" 41%. Only checking the number against the incidents and period scores well. Six rows were also counted by hand before the engine ran. |
| **Integrity and robustness** | The rows are not published, so the hidden test half stays hidden. The generator scripts are private for the same reason and available to judges on request. No two questions are more than 80% alike. The wrong answers have the same format and length as the right ones (the longer answer is the right one only 52% of the time). Wrong uptimes are too high in 55 pairs and too low in 90. Conflict of interest is disclosed in [METHOD.md](evaluator/METHOD.md#disclosure). |
| **Reproducibility and protocol compatibility** | Uploaded through the documented `POST /api/evalpool/submissions` with an EIP-191 signature. [evaluator/receipts.json](evaluator/receipts.json) has each upload's body SHA-256 and the node's reply (115 + 30 received, accepted and admitted, 0 rejected), plus every row's hash and state. Checker: [evaluator/check.py](evaluator/check.py). Signed upload: [evaluator/upload.mjs](evaluator/upload.mjs). |
| **Useful evaluation coverage and demonstrated improvement** | Three pools, and SLA_COMPLIANCE is mandatory for two missions. All three pools now have active snapshots used for ranking (SLA from epoch 62, uptime from 60, API health from 58; SLA and uptime have since been refreshed at epochs 101 and 107), and our rows are 37%, 46% and 41% of them. We were the 2nd contributor for SLA, the 3rd for uptime and the 4th for API health, so our material helped each pool reach the number of contributors it needed to go live. No scoring module is registered for SLA_COMPLIANCE yet. At the last scored epoch, the #1-ranked SLA miner (score 0.9985) answered 2 of our 17 hand-counted vendor-months and got 0 right. These pairs teach the opposite: the right number for the period asked, over a well-formatted wrong one. |
| **Documentation and integration clarity** | [evaluator/METHOD.md](evaluator/METHOD.md): questions, right answers, each wrong method with counts, shortcuts tested, what stays private and why, limits. |
| **Organic growth, education, and developer activation** | [Add SLA pairs of your own](#add-sla-pairs-of-your-own) below. |

### Uptime and API health pairs

Built from **real probes** of 160 public addresses made on 25 Nov 2026: sites, APIs, package registries, deliberately broken TLS hosts, closed ports, domains that do not resolve, and endpoints that return 4xx and 5xx by design. Each pair puts the right report of that probe against one realistic mistake in the same format:

| Wrong answer | Uptime | API health |
|---|---|---|
| A reachable address answering 401/403/404 called down | 29 | |
| A 5xx, timeout, DNS or TLS failure called up, or given made-up figures | 38 | |
| A failing or refusing endpoint called healthy | | 59 |
| A verdict that contradicts its own status code or facts | 30 | 19 |
| A healthy endpoint falsely called slow | | 37 |
| An answer about a different address | 30 | 18 |
| "Could not verify" on an address that answered | 31 | |
| A private or cloud-metadata address actually fetched | 2 | 5 |

Shortcuts do not work ([evaluator/stats-uptime-health.json](evaluator/stats-uptime-health.json)): for uptime, "says up wins" is right 90 of 160 times and "longer wins" 85; for health, "says not healthy wins" 64 of 138 and "longer wins" 81. Node replies and body hashes: [evaluator/receipts-uptime-health.json](evaluator/receipts-uptime-health.json).

### Add SLA pairs of your own

The pool is live with 4 contributors. More pairs from more builders make the ranking harder to game. If you run or test an SLA miner, your own pairs count:

1. Write one question per line with a better and a worse answer. Each answer is the intent's own output written as a JSON string, the better one with `uptime_pct` and `compliant`; [evaluator/example.jsonl](evaluator/example.jsonl) has two lines in the right shape (Jira 2026-06 and Sanity 2026-10, from their status histories). The prompt needs 16+ characters and each answer 8+.
2. Check the file: `python3 evaluator/check.py evaluator/example.jsonl checked.jsonl` (then your own file in place of the example). It prints `kept 2, bad 0` for the example, and names the line and the reason for any row the pool would refuse.
3. See what would be signed, then send it: `npm i viem && CONTRIBUTOR_PRIVATE_KEY=0x... node evaluator/upload.mjs checked.jsonl SLA_COMPLIANCE_GENERAL` prints the submitter, row count and body hash; add `--send` to upload. There is no fee. Upload your own pairs, not the example.
4. Look up your rows with the first `curl` line above, using your own address.

Telegraph's own guide: [Contribute evaluation data](https://github.com/telegraphprotocol/telegraph-docs).

---

## MONEY OWED repos

Each partner's work has its own repo, with its own results and a way to rerun them. The partner repos install the MONEY OWED engine from the main repo.

| Repo | What it is |
|---|---|
| [moneyowed](https://github.com/Jennycruzy/moneyowed) | The app: website, Telegram bot, command line, MCP server and agent integrations ([live](https://moneyowed.vercel.app)) |
| **moneyowed-sla** | This repo. Telegraph miner 6198: SLA compliance, uptime, API health and contract answers for any buyer, with a daily public accuracy check |
| [moneyowed-mainnet](https://github.com/Jennycruzy/moneyowed-mainnet) | Every mainnet transaction (real USDC on Solana and Base), rechecked with one command |
| [moneyowed-nvidia](https://github.com/Jennycruzy/moneyowed-nvidia) | NVIDIA (#22, #23): Nemotron in the NeMo Agent Toolkit with MONEY OWED's tools, cost per completed job and results in dollars |
| [moneyowed-tencent](https://github.com/Jennycruzy/moneyowed-tencent) | Tencent (#30, #02): support requests resolved with Hunyuan, against Hunyuan alone |
| [moneyowed-statseeker](https://github.com/Jennycruzy/moneyowed-statseeker) | Statseeker, Walmart, CVS (#39-#44): carrier SLA credits across 2,000 stores from Statseeker telemetry |

## Accounts

- Miner and evaluation contributor wallet: `0x2d87B538e3beD8C9c44Df502B3a816D76da09A31`. The miner was registered from this wallet, and the pairs are credited to it.
- Telegraph Diamond (testnet): `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`

## Licence

MIT, see [LICENSE](LICENSE).
