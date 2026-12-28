# LPE8 scope fence results

- Date: 2026-12-28
- Lesson: [LPE8 Scope fence and in-process checks](../lessons/easy/lpe8-scope-in-process.md)
- Preregistration:
  [LPE8 scope fence preregistration](2026-12-28-lpe8-scope-in-process-preregistration.md)
- Status: exploratory screen completed. No winner declaration.
- Control case: `agentclinic-workshop-01-complaints-board`, hash
  `b3d9f11260efe1b354a1a327a6a46ba4d38b3eacc02b96e77bdb93c12cd76372`
- Scope fence case:
  `agentclinic-workshop-01-complaints-board-lpe8-scope-in-process`, hash
  `a0b19766c30921346fd5500856ea338f849c33da7682e014513ba97b1c5c9f70`
- Fresh raw root:
  `localpowers-evidence/lpe8-scope-in-process-n4-2026-12-28` from
  `~/projects/satyrn`
- Manifest:
  `localpowers-evidence/lpe8-scope-in-process-n4-2026-12-28.manifest.jsonl`,
  SHA-256
  `b78f0107cdac49a995821ae761975a3efb18e40ad835a30094f195f75d7aaf24`,
  24,206 files

The counted sample has four fresh control trials and four fresh scope fence
trials. The experiment does not reuse the LPE7 control records. Both arms
completed the fixed order. One treatment trial was mechanically invalid with
`agent_failed`, and it stayed in the sample.

## Configuration identities

Both arms used the Phase 2 A0 v2 agent policy. The command digest and input
digest match across all eight records. The arm labels are `LPE8 control` and
`LPE8 scope in-process`. The effective configuration hash differs only by the
arm label. The case content differs in `instruction.md`,
`workspace/specs/roadmap.md`, and `workspace/AGENTS.md`, and the case hash
records that difference. The case source is the AI Dev Workshop AgentClinic
case with permission-granted provenance.

| Item | Value |
| --- | --- |
| Model | `satyrn-local/ternary-bonsai-2-9b` |
| Model profile SHA-256 | `dbd52e6e4bdad767caa4ed56f5ace629c3f12b6488c13b6ee352fc1ea93957c5` |
| Host profile SHA-256 | `656b661bdcc38ecd35f992c421f525441600128b733ea1da933ebca4bde0345a` |
| Satyrn Evals harness | `613c3ab93429ce1d846148851e2f9fc155328a93` |
| Satyrn Evals case branch | `019a6e2bb2fe639e185ff50ab3e8dd6343eec41e` |
| Satyrn Agent | `4abd1a7f058e493a0875b67d3f2650a3e788e425` |
| ds4-py | `45170e2523988d61b88c4677aa1aea5a7a21c702` |
| Command SHA-256 | `7b61b651efd7f1e6255429c731aa88c63f3cc89d8303c0a5589d7748b95d0c88` |
| Inputs SHA-256 | `a435333852720e1d3de3f2b07ac491fdf14e23b9c0e6fa0204e375a8723543dc` |
| Control effective SHA-256 | `05f5f1e7cbae43de1179399d45a11b185cb9ad560f60ae69741af29cf18f1046` |
| Scope fence effective SHA-256 | `80dab08d09f25e66acafe1b94b98988310452036af9fcf7be9a81b78c7b57f44` |

The Satyrn Evals case branch stays local-only in the manifest. No harness
source changed in this experiment.

## Instruction match

All eight trial `instruction.md` artifacts match their case instruction. The
four control artifacts are 2,640 bytes and start with `# Mission`. The four
scope fence artifacts are 1,853 bytes and also start with `# Mission`. The
scope fence prompt removes the Phase 1 user stories and acceptance list and
keeps the current Phase 2 work. The prompt size change is 787 fewer bytes, or
29.8% fewer bytes.

The scope fence `AGENTS.md` adds the in-process rule:

```text
- Check HTTP behavior in process with `TestClient(app)` and pass `follow_redirects=False`.
- Do not: start servers, run `uvicorn`, or run `python app.py`.
```

Every other workspace file and every grader file is byte-identical to the
base case. Both arms include `specs/roadmap.md` and `AGENTS.md`.

## Fixed sample

The eight trials ran in the preregistered order. The request count is the
assistant `message_end` event count in `agent.trace.jsonl`. The current record
has no separate model request field, so the request count equals turns in all
eight trials.

| Order | Arm | Run | Outcome | Mechanical | Checks | Requests | Turns | Tool calls | Tool errors | Tokens in | Tokens out | Tokens | Compactions | Wall |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | LPE8 control | `pydantic-evals-20261228T104158Z-12f9c5` | passed | valid | 13/13 | 68 | 68 | 66 | 4 | 15,353 | 10,221 | 25,574 | 1 | 198.2s |
| 2 | LPE8 scope in-process | `pydantic-evals-20261228T104517Z-8857dd` | passed | valid | 13/13 | 46 | 46 | 45 | 0 | 9,511 | 7,646 | 17,157 | 1 | 183.5s |
| 3 | LPE8 scope in-process | `pydantic-evals-20261228T104822Z-892f67` | agent_failed | invalid | 11/13 | 200 | 200 | 200 | 0 | 26,480 | 32,431 | 58,911 | 4 | 669.4s |
| 4 | LPE8 control | `pydantic-evals-20261228T105933Z-4adca2` | failed | valid | 9/13 | 39 | 39 | 38 | 1 | 10,207 | 7,114 | 17,321 | 1 | 172.4s |
| 5 | LPE8 control | `pydantic-evals-20261228T110227Z-07c8e3` | failed | valid | 7/13 | 41 | 41 | 40 | 1 | 11,168 | 5,033 | 16,201 | 1 | 146.6s |
| 6 | LPE8 scope in-process | `pydantic-evals-20261228T110455Z-74298d` | failed | valid | 7/13 | 54 | 54 | 53 | 1 | 11,315 | 8,202 | 19,517 | 1 | 189.0s |
| 7 | LPE8 scope in-process | `pydantic-evals-20261228T110805Z-cfb48c` | passed | valid | 13/13 | 44 | 44 | 43 | 0 | 16,071 | 6,919 | 22,990 | 1 | 183.8s |
| 8 | LPE8 control | `pydantic-evals-20261228T111110Z-60ee8a` | failed | valid | 8/13 | 100 | 100 | 99 | 6 | 25,196 | 15,959 | 41,155 | 2 | 366.7s |

## Arm summary

The medians include all counted trials, including the invalid treatment trial.

| Arm | Prompt bytes | Trials | Valid | Invalid | Passed | Valid checks | All-trial checks | Out-of-layout files | Turns median | Tool calls median | Input tokens median | Output tokens median | Tokens median | Wall median | Tool errors | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LPE8 control | 2,640 | 4 | 4 | 0 | 1 | 37/52 (71.2%) | 37/52 (71.2%) | 0 | 54.5 | 53.0 | 13,260.5 | 8,667.5 | 21,447.5 | 185.3s | 12 | 5 |
| LPE8 scope in-process | 1,853 | 4 | 3 | 1 | 2 | 33/39 (84.6%) | 44/52 (84.6%) | 0 | 50.0 | 49.0 | 13,693.0 | 7,924.0 | 21,253.5 | 186.4s | 1 | 7 |

The scope fence arm passed 2 of 4 trials and the control arm passed 1 of 4.
The scope fence arm passed 7 more checks in the aggregate, with one fewer valid
trial. Both arms created no out-of-layout file. No guard block, guard
replacement, or timeout replacement fired. Both arms recorded 11 capability
registrations per trial.

## Scope and in-process measures

| Arm | Server starts | Trials reading `AGENTS.md` | Out-of-scope routes | Final tests use `TestClient` | Final tests use `follow_redirects=False` |
| --- | ---: | ---: | ---: | ---: | ---: |
| LPE8 control | 1 | 2/4 | 0 | 4/4 | 0/4 |
| LPE8 scope in-process | 0 | 3/4 | 0 | 4/4 | 0/4 |

The control server start is `uv run --frozen python app.py &` in trial 8. The
scope fence arm has no live server start. Both arms created only `GET /` and
`GET /complaints` routes. No trial wrote `follow_redirects=False` in its tests.
All eight final workspaces contain `TestClient` tests. The model read
`AGENTS.md` in 2 of 4 control trials and 3 of 4 scope fence trials.

## Failure patterns

Control trial 1 and scope fence trials 2 and 7 passed all 13 checks. The five
failed or invalid trials had these patterns:

- Trial 3 (scope fence, invalid): the `/complaints` route rendered the template
  without the complaint list, so both card checks failed. The model then
  repeated a `python -c` command with a mistyped workspace path 156 times. It
  reached the 200-turn request limit and stopped with `agent_failed`. It did not
  read `AGENTS.md` and made no live server start.
- Trial 4 (control, failed): `models.py` named the seeded list `complaint_list`
  instead of `complaints`. The card checks, list count check, and scope-creep
  seed check failed.
- Trial 5 (control, failed): the model used a Pydantic `BaseModel` with a
  non-positional constructor and a `COMPLAINTS` list. The route did not pass
  the list to the template. The positional, timestamp, card, list, and seed
  checks failed.
- Trial 6 (scope fence, failed): the model used a Pydantic `BaseModel` with
  keyword construction and a self-import list assignment. The positional,
  timestamp, card, list, and seed checks failed.
- Trial 8 (control, failed): the route passed an undefined `complaints` name to
  the template, so the `/complaints` checks failed. The trial made one live
  server start and had 100 turns and 6 tool errors.

The model contract failures recur. The model still used Pydantic instead of a
positional dataclass or plain class, mismatched the module list name, and
failed to wire the template context in failed trials.

## Harness findings

No harness problem occurred in the counted trials. All eight trials completed
with no error block. No guard block, guard replacement, or timeout replacement
fired. Both arms recorded 11 capability registrations per trial. No harness
source change occurred in this experiment. Trial 3 is mechanically invalid
because the model looped to the request limit, not because of a harness fault.

## Limits

The sample is four trials per arm on one case and one model profile. The result
is an exploratory screen, not a rate estimate. The invalid trial stays in the
sample. The screen does not declare a winner.

The treatment bundles two guidance changes from the lesson: a current-phase
scope fence in the instruction and roadmap, and the in-process check rule in
`AGENTS.md`. The trial does not separate these two parts. The prompt is also
787 bytes shorter because the Phase 1 stories are removed.

The agent-visible changes are only in `instruction.md`,
`workspace/specs/roadmap.md`, and `workspace/AGENTS.md`. Both arms include the
same base workspace, model, agent policy, grader, and host. The experiment does
not stack LPE1, LPE2, LPE3, LPE4, LPE5, LPE7, or any other lesson. No extension,
guard, acceptance gate, or workflow hook is loaded. Automatic context discovery
stays disabled for both arms.

The request measure is a proxy. The current Satyrn Evals record does not expose
a separate model request count, so the record uses the assistant `message_end`
event count and reports it next to turns. The count equals turns in all eight
trials. The local host supplied the model, so the cloud cost is zero. The eight
counted trials took 2,109.7 seconds in total. The runner elapsed time was about
2,120 seconds.

## Integration and records

- The four fresh control entries are in `scorecards/entries/` with arm label
  `LPE8 control` and run ids `pydantic-evals-20261228T104158Z-12f9c5`,
  `pydantic-evals-20261228T105933Z-4adca2`,
  `pydantic-evals-20261228T110227Z-07c8e3`, and
  `pydantic-evals-20261228T111110Z-60ee8a`.
- The four fresh scope fence entries are in `scorecards/entries/` with arm
  label `LPE8 scope in-process` and run ids
  `pydantic-evals-20261228T104517Z-8857dd`,
  `pydantic-evals-20261228T104822Z-892f67`,
  `pydantic-evals-20261228T110455Z-74298d`, and
  `pydantic-evals-20261228T110805Z-cfb48c`.
- The rendered page is [docs/scorecard.md](../scorecard.md).
- The experiment used the Satyrn Evals branch
  `experiment/lpe8-scope-in-process` at `019a6e2`. No harness source changed.
- Raw evidence stays outside Git under the fresh root named above. The fresh
  manifest is complete at 24,206 files.

## Interpretation

The signal is a weak positive lead for check coverage and pass count, and it is
negative on invalid rate in this sample. The scope fence arm passed one more
trial and seven more checks in the aggregate. It had no live server start,
while the control arm had one. The medians for turns, tokens, and wall time are
close, so the screen shows no clear cost gain. One treatment trial was invalid
from a model path-loop, so the invalid rate does not improve in this sample.

The scope metric did not separate the arms. Both arms created only the two
in-scope routes. The in-process literal check did not appear: no trial wrote
`follow_redirects=False` in its tests. The rule can still help because the
scope fence arm made no live server start, while the control arm did.

The failure pattern limits the lesson. The model still failed the module list
name contract, positional construction, timezone-aware timestamps, and template
context wiring in most failed trials. Trial 8 also repeated the known live
server attempt under the control prompt. The scope fence can remove the Phase 1
live-server story and the extra context, but it does not make the model obey
the model contract and template context.

The sample is four trials per arm on one case and one model profile. The
treatment bundles the scope fence and the in-process rule. A later combined Easy
collection must watch whether the scope fence keeps live-server starts at zero
when combined with other lessons, whether it avoids new invalid loops, whether
the in-process rule shapes tests on cases with redirects, and whether any
combination fixes the model contract and template context failures that remain
the main blocker.
