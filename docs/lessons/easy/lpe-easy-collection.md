# LPE Easy collection

Combine the supported Easy prompt and project configuration changes and compare
them with a fresh matched plain control at n=4 per arm.

- **Lesson:** LPE Easy collection
- **Status:** measured exploratory fixed-sample block. No winner.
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

- Fresh raw root: `localpowers-evidence/lpe-easy-collection-n4` from
  `~/projects/satyrn`, outside Git
- Manifest SHA-256:
  `9c17c464343a149a17477f87fa96160ed2702c0b47492d8de6fec25c0f3edbbc`
  for 24,604 files
- Preflight logs and analysis script:
  `localpowers-evidence/lpe-easy-collection-preflight/`, outside Git
- Localpowers preregistration commit: `dedc299`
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

## Validation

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

## Interpretation

In this fixed n=4 block, collection had 4 valid passes and 4 all-record 13/13
scores out of 4 slots against control 0 and 0, this is descriptive evidence at
n=4. The fixed-sample and valid-only measures agree because no slot was invalid
or missing. The block meets the preregistered condition for a higher-n
confirmation proposal: a fixed-sample pass difference of two or more slots for
collection with clean configuration checks. It declares no winner and makes no
rate or significance claim. It does not use `satyrn-evals report` for a winner
decision and does not pool these trials with historical controls.

The result shows that public-contract precision plus verification guidance can
move the concrete failure modes measured on this case. It does not show that
generic Easy persuasion transfers to harder cases. The bundle mixes prompt,
project note, roadmap, and pytest configuration changes, so the block does not
separate the contribution of each factor. The seven out-of-layout root files in
two collection trials remain a layout-discipline caveat even with perfect check
scores.

The sample is one case, one model, one Mac Metal host, and one harness stack. It
does not apply to Pi, extensions, guards, or workflow hooks. The combined
collection is a credible Easy starting line for a higher-n confirmation run on
this case and stack. It is not yet a permanent starting line or a general Easy
result. No follow-up run starts without parent-thread or user approval.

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
