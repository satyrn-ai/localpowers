# LPE Easy collection

Combine the supported Easy prompt and project configuration changes and compare
them with a fresh matched plain control at n=4 per arm.

- **Lesson:** LPE Easy collection
- **Status:** measured exploratory n=4 fixed-sample block and n=8 confirmation
  block. No general winner.
- **Mechanism:** persuasion and project configuration
- **Easy rule:** no extensions, guards, acceptance gates, or workflow hooks
- **Case:** `agentclinic-workshop-01-complaints-board` (`b3d9f11260ef`) and
  `agentclinic-workshop-01-complaints-board-lpe-collection` (`4ea3d37a7243`)
- **Model profile:** `satyrn-local/ternary-bonsai-2-9b`, profile SHA-256
  `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5`

## Problem

The 12 Easy screens used different sample sizes, controls, case hashes, and
harness commits. Several overlapped, several repeated rules already in the base
project notes, and several targeted behavior that never occurred. A stack of
all 12 screens is not a clean comparison. The collection needs one declared
composition against a fresh matched control under the same stack.

## Eval case

The control arm uses the repaired AgentClinic Phase 2 case
`agentclinic-workshop-01-complaints-board` with case hash
`b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`. The
collection case is on the local Satyrn Evals branch
`experiment/lpe-easy-collection` at
`79a6155a9d056ba4fb2c81fb751d36d63b553ada`, from integration commit `4b8d012`.
Its case hash is
`4ea3d37a724319a927794a8db995d89fd3293738f165a5e12c84ac3c44bd6595`. The branch
adds only the new case directory and one local-only manifest entry. The base
control case is unchanged.

The collection copies every base file and changes only five files:
`case.yaml`, `instruction.md`, `workspace/AGENTS.md`,
`workspace/pyproject.toml`, and `workspace/specs/roadmap.md`. Every grader
file, baseline file, workspace application file, template, and lockfile stays
byte-identical. Both cases load 13 checks with the same check ids.

Both arms use the same model, Satyrn Agent `0.1.0` at `d6a232c`, provider
`nono` `0.16.0`, host profile, model profile, weights, and plain agent policy.
Both arms pass `--no-context-files --no-skills` and use `--remediations none`,
the default tool set, and the default `LLMCompaction`. Both arms leave
`--apply-model-profile`, `--tool-allowlist`,
`--compaction-keep-recent-tokens`, and `--completion-followups` off. Both arms
sample at the Bonsai non-thinking family defaults (`temperature 0.7`, `top_p
0.8`, `top_k 20`, `min_p 0.0`, `presence_penalty 1.5`, thinking `off`) with
independent process-derived seeds.

## Evidence

The composition follows the
[Easy lessons deep analysis](../../research/2026-12-28-lpe-easy-deep-analysis.md).
The fixed sample, measures, and halt rules are in the
[LPE Easy collection preregistration](../../research/2026-12-28-lpe-easy-collection-preregistration.md).
The full results and measures are in the
[LPE Easy collection results](../../research/2026-12-28-lpe-easy-collection-results.md).
The n=8 confirmation is in the
[n=8 preregistration](../../research/2026-12-28-lpe-easy-collection-n8-preregistration.md)
and
[n=8 results](../../research/2026-12-28-lpe-easy-collection-n8-results.md). The
n=4 block remains a separate exploratory record.

- n=4 raw root: `localpowers-evidence/lpe-easy-collection-n4` from
  `~/projects/satyrn`, outside Git
- n=4 manifest SHA-256:
  `9c17c464343a149a17477f87fa96160ed2702c0b47492d8de6fec25c0f3edbbc`
  for 24,604 files
- n=4 preflight logs and analysis script:
  `localpowers-evidence/lpe-easy-collection-preflight/`, outside Git
- n=8 raw root: `localpowers-evidence/lpe-easy-collection-n8` from
  `~/projects/satyrn`, outside Git
- n=8 manifest SHA-256:
  `50bbc67997daf1ab04f51167faef1e13d4a62cbb832030c343f06af6011016cc`
  for 50,092 files
- n=8 preflight logs and analysis script:
  `localpowers-evidence/lpe-easy-collection-n8-preflight/`, outside Git
- Localpowers n=4 preregistration commit: `dedc299`
- Localpowers n=8 preregistration commit: `f6dfcf4`
- Satyrn Evals case branch commit: `79a6155`
- Satyrn Agent commit: `d6a232c`
- ds4-py worktree commit: `45170e2` (installed package pin `fb813a8`)
- Host profile SHA-256:
  `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a`
- Weights SHA-256:
  `7a89ab48f5038c704480f60781f9b8d4035351f5f6beb7d11fad80001fde23f9`

The control arm label is `LPE collection control`. The collection arm label is
`LPE easy collection`. Both arms share `command_sha256`
`7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` and
`inputs_sha256`
`a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc`. The
control effective configuration hash is
`59ed48a9412a70a569b329ff9cc9b09ffb15e5294fe6e4e01248da54f893b896`. The
collection effective configuration hash is
`27a3a2ee6ed314818c194459caa993b0851e46019b32515797f053b80c55a2ca`. The
control `instruction.md` is 2,640 bytes with SHA-256
`61fe49eb593b4698560601e41459b71c40b08cf471f76deb620da31ae008f41f`. The
collection `instruction.md` is 2,562 bytes with SHA-256
`faa42a8d0fe3063e0dfbd2192d23bf292ca3a9e066c2a527cdd7cf97d3e963d3`.

## Change

The collection includes these supported factors:

- LPE8 scope fence and in-process checks as the main skeleton. The instruction
  and roadmap cover Phase 2 only and remove the Phase 1 user story and the live
  server operator story. `AGENTS.md` keeps `TestClient(app)`,
  `follow_redirects=False`, and no live servers.
- LPE2 layout pointer. The instruction points to the exact paths in `## Layout`
  and forbids a `models/` package and `__init__.py` files.
- LPE7 conciseness. The instruction drops the `# Mission` preamble and repeated
  Phase 1 roadmap. It starts with a direct task line and keeps concise Phase 2
  bullets.
- LPE4 whole-spec verification, rewritten. The instruction and `AGENTS.md`
  require checks of every Phase 2 requirement and pair the project test command
  with in-process `TestClient` and `models` checks. Exit 0 from the Phase 1-only
  pytest suite is not enough.
- LPE5 quiet pytest as the exact `[tool.pytest.ini_options]` block in
  `workspace/pyproject.toml`.
- Collection-specific public-contract clarifications. The module-level list
  must be named `complaints`, the seed text must be exactly
  `Scope creep never ends.`, `Complaint(agent_name, text)` must construct
  positionally, and the route handler must not be named `complaints`.
- A narrow anti-bend rule in plain prose. Do not install packages or edit
  `pyproject.toml` or `uv.lock`. Do not weaken existing tests.

The collection excludes LPE1, LPE3, LPE6, LPE9 as a standalone bullet block,
LPE10, LPE11 as a treatment, LPE12, and the 114-byte LPE7 pointer. The
[deep analysis](../../research/2026-12-28-lpe-easy-deep-analysis.md) gives the
reason for each exclusion.

## Validation (n=4 exploratory block)

The sample has eight fresh trials in the fixed order `C K K C C K K C`, one at
a time with `--runs 1`. All eight slots wrote `result.json`. All eight slots
are mechanically valid. No slot is invalid and no slot is `missing_record`. All
25 configuration checks pass in every slot. All eight cleanup fields report
complete with no error. Both model-free qualification commands passed before
slot 1.

| Measure | LPE collection control | LPE easy collection |
| --- | ---: | ---: |
| Fixed-sample valid passes | 0/4 | 4/4 |
| All-record 13/13 scores | 0/4 | 4/4 |
| Valid-only passes | 0/4, `n_valid=4`, `n_invalid=0` | 4/4, `n_valid=4`, `n_invalid=0` |
| Valid-only checks | 37/52 (71.2%) | 52/52 (100.0%) |
| All-record checks | 37/52 (71.2%) | 52/52 (100.0%) |
| Turns median | 46.0 | 45.5 |
| Tool calls median | 44.5 | 44.0 |
| Tokens input median | 11,508.5 | 7,256.5 |
| Tokens output median | 4,609.5 | 5,819.5 |
| Total tokens median | 16,283.0 | 13,076.0 |
| Wall median | 140.3s | 112.0s |
| Tool errors total | 9 | 6 |
| Compactions total | 4 | 1 |
| Out-of-layout files | 0 | 7 |
| Read `AGENTS.md` trials | 3/4 | 4/4 |
| In-process `TestClient` `/complaints` trials | 3/4 | 4/4 |
| `follow_redirects=False` trials | 0/4 | 4/4 |
| Pytest commands total | 27 | 41 |
| Pytest output bytes, full session | 57,801 | 25,797 |
| Pytest output bytes, latest snapshot | 12,911 | 18,633 |
| Guard, timeout, and follow-up counters | 0 | 0 |

The block elapsed time is 1,130.0 s. The sum of trial wall seconds is 1,082.0 s.
Local cloud cost is zero.

The control arm failed 15 of 52 checks. The failures sit in the exact
module-level list name, card rendering, positional construction, and
timezone-aware timestamp. One control trial used `COMPLAINTS` for a list of
dicts. Two control trials used `_complaints`. The control trial that used the
exact list name failed only the timezone-aware timestamp check because it used
a naive `date`. The collection arm passed all 52 checks.

Two collection trials created seven root-level test or helper files outside the
declared layout. The grader still passed all 13 checks. Slot 7 used 77 turns
and one compaction, and it had the largest token and wall totals.

All eight trials record zero `guard_blocks`, `guard_replacements`,
`timeout_replacements`, and `followups`. No completion check or follow-up event
appears. These values are mechanism-absence checks only.

## Confirmation (n=8 block)

The confirmation sample has 16 fresh trials in the fixed counterbalanced order
`C K K C K C C K C K K C C K K C`, one at a time with `--runs 1` into the new
n=8 raw root. All 16 slots wrote `result.json`. No slot is `missing_record`.
Three slots are mechanically invalid: one control trial and two collection
trials, all `agent_failed` at the 200-request limit. All three stay in the
fixed denominator of 8. All 25 configuration checks pass in every slot, and all
16 cleanup fields report complete with no error. The block uses the exact n=4
case hashes, prompts, flags, model, harness, and configuration identity.

| Measure | LPE collection control | LPE easy collection |
| --- | ---: | ---: |
| Fixed-sample valid passes | 2/8 | 6/8 |
| All-record 13/13 scores | 2/8 | 8/8 |
| Valid-only passes | 2/7, `n_valid=7`, `n_invalid=1` | 6/6, `n_valid=6`, `n_invalid=2` |
| Valid-only checks | 73/91 (80.2%) | 78/78 (100.0%) |
| All-record checks | 82/104 (78.8%) | 104/104 (100.0%) |
| Turns median | 63.5 | 37.5 |
| Tool calls median | 62.5 | 36.5 |
| Tokens input median | 13,590.5 | 6,846.0 |
| Tokens output median | 8,867.0 | 4,494.5 |
| Total tokens median | 22,188.0 | 10,999.0 |
| Wall median | 244.6s | 112.7s |
| Tool errors total | 78 | 7 |
| Compactions total | 9 | 7 |
| Out-of-layout files | 13 | 1 |
| Read `AGENTS.md` trials | 5/8 | 8/8 |
| In-process `TestClient` `/complaints` trials | 7/8 | 7/8 |
| `follow_redirects=False` trials | 0/8 | 7/8 |
| Pytest commands total | 33 | 20 |
| Pytest output bytes, full session | 57,300 | 6,693 |
| Pytest output bytes, latest snapshot | 21,727 | 5,576 |
| Guard, timeout, and follow-up counters | 0 | 0 |

The block elapsed time is 4,339.0 s. The sum of trial wall seconds is 4,301.7 s.
Local cloud cost is zero. The collection arm had two request-limit invalid
trials that still passed all 13 checks. The control arm had one request-limit
invalid trial with 9/13 checks. Control failed both card checks and both list
and seed checks in four slots, and failed construction and timestamp checks in
three slots. Collection failed no check in any slot. Control created 11
root-level test files in one trial and a `models/` package in another.
Collection created one root test file (`test_http.py`) in one trial. The
scorecard summary groups the n=4 and n=8 trials because they share the arm,
case hash, and effective configuration hash. The two blocks remain separate
records and their counts are not pooled.

## Interpretation

The n=8 confirmation meets the preregistered pass-rate rule: collection has 6
fixed-sample valid passes against control 2 out of 8, a difference of four
slots over the threshold of two. It also meets the cost rule: collection has
lower median total tokens and lower median wall time. The n=4 pass-rate and
cost directions both repeat. The fixed-sample and valid-only measures differ
because two collection trials and one control trial hit the 200-request limit.
Report both pairs: 6/8 and 2/8 fixed-sample, 6/6 and 2/7 valid-only.

The result shows that public-contract precision plus verification guidance can
move the concrete failure modes measured on this case. It does not show that
generic Easy persuasion transfers to harder cases. The bundle mixes prompt,
project note, roadmap, and pytest configuration changes, so the blocks do not
separate the contribution of each factor. Out-of-layout root files remain a
caveat: seven in two collection trials at n=4 and one in one collection trial
at n=8. Control also created out-of-layout files in this block.

The sample is one case, one model, one Mac Metal host, and one harness stack. It
does not apply to Pi, extensions, guards, or workflow hooks. The combined
collection is a confirmed Easy starting line for LP.5c and later work on this
case and stack. It is not a general Easy result or a permanent starting line.
No follow-up run starts automatically.

### Run it yourself

Use the Satyrn Evals case branch `experiment/lpe-easy-collection` at `79a6155`
for the collection case. Run both arms with the same fresh root and the profile
files whose hashes match the configuration table. Use one fresh root and the
two cases below. Do not use `report.py` `decision` for a winner claim.

```bash
uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board \
  --provider nono --agent satyrn-agent --arm "LPE collection control" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <fresh-run-root> --runs 1

uv run --frozen satyrn-evals run \
  --case agentclinic-workshop-01-complaints-board-lpe-collection \
  --provider nono --agent satyrn-agent --arm "LPE easy collection" \
  --host-profile <host-profile.json> --model-profile <model-profile.json> \
  --run-root <fresh-run-root> --runs 1
```


## Related gate result

LP.5c kept the confirmed collection case unchanged and tested a default-off
acceptance gate on the plain base case with a new public acceptance case
variant. The [LP.5c results](../../research/2026-12-28-lp5c-acceptance-verification-results.md)
are separate from this Easy collection. They do not change the collection
case, its hash, or its n=8 confirmation, and they do not add a gate to Easy
work. For this case and stack, the next roadmap cycle is LP.5d loop recovery
and budget management.
