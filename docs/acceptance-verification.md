# Acceptance verification

Acceptance verification decides when an evaluation agent can declare a task
complete. It uses one authoritative public acceptance check from the case and a
bounded completion gate in Satyrn Agent.

The policy is off by default. An evaluation arm selects it with explicit
flags. The hidden grader remains the final authority for a trial.

The preregistered n=8 comparison is complete. See [Measured result](#measured-result).

## Terms

An acceptance check is a public test that the case declares. It examines the
public contract of the task workspace.

A completion gate is the Satyrn Agent policy that rejects a final answer until
the acceptance check passes.

False completion is a trial where the agent ends with exit code 0 while the
hidden grader finds one or more failed checks.

## Case and arm separation

The case owns the acceptance check. The case declaration names the check file
and the command. The case hash covers the check file bytes and the command.

The arm owns the enforcement mode. The arm flags select `RequireVerification`,
`Goal`, or both. The arm does not change the case hash.

The base Phase 2 case and the confirmed Easy collection case stay unchanged.
The LP.5c case `agentclinic-workshop-01-complaints-board-lp5c-acceptance` is
kept for historical comparison. The corrected revision is
`agentclinic-workshop-01-complaints-board-lp5c-acceptance-r2`. Its public
acceptance check loads `models.py` by file path, the same file identity that
the hidden grader uses. A `models/` package that shadows `models.py` cannot
pass the public check.

### Case declaration

A case can declare one acceptance check under `inputs.acceptance`:

```yaml
inputs:
  instruction: instruction.md
  workspace: workspace
  acceptance:
    file: acceptance/test_phase2_acceptance.py
    command:
      - "{python}"
      - "-m"
      - "pytest"
      - "-q"
      - "acceptance/test_phase2_acceptance.py"
```

The `file` path is relative to the case workspace. The loader refuses a missing
file, a path outside the case, an empty command, and a command without the
`{python}` placeholder. The case hash includes the acceptance file bytes and
the declaration. The record input digest includes the acceptance file digest.

## What decides completion

Only the declared acceptance command decides completion acceptance. The
command must exit 0 after the last code edit. The check file must match the
approved digest before the command starts and after it finishes. The command
has a 60-second limit.

The model can write its own tests. Those tests do not satisfy the completion
gate as acceptance. The Phase 1-only `pytest tests` command can satisfy
`RequireVerification` as a general test command. `Goal` starts the declared
acceptance command itself, so a weak self-written test cannot make the final
answer accepted.

The hidden grader stays outside the agent sandbox. A `goal_accepted` event
does not make a trial pass. The grader still decides the result.

## Rejection and acceptance

The policy has two parts.

1. `RequireVerification` sends the agent back when an edit has no passing
   verification command after it. The policy allows `max_attempts=2` redirects
   and uses the default verification command patterns. A redirect emits
   `verification_redirect`. An unverified ending emits
   `completion_unverified`.
2. `Goal` examines the final output with a verifier. The verifier starts the
   acceptance command and examines the digest. It accepts the output when the
   command passes and the digest matches. It rejects the output with a short
   gap when the command fails, times out, cannot start, or the digest differs.
   The policy sets the Agent output retry budget to 2. Each check emits
   `acceptance_check`, each rejection emits `goal_rejected`, and each accepted
   final output emits `goal_accepted`.

A rejection after the retry limit emits `goal_exhausted` only when the
output-retry error is a Goal `model_retry` exhaustion. An unrelated model
fault after a rejection keeps its agent-failure classification. Satyrn Agent
exits with code 1. Satyrn Evals records a genuine Goal exhaustion as
`status: "failed"` and `mechanical_status: "valid"`, with a completion
rejection in its trace. A request limit, wall limit, parser fault, cleanup
fault, proxy fault, or grader fault keeps its current classification and
remains invalid when it is a mechanical fault.

## Trust boundary

The acceptance check is public by design. The agent can read it and start it.
The agent can also change it in its workspace. The gate recomputes the approval
digest before it starts the check and before it accepts the output. A changed
check file fails the gate.

The hidden grader is not visible to the agent. The gate cannot change grader
files or the trial result. The public check can make the task easier because
the model can read the contract. An evaluation comparison therefore uses the
same case in the control arm and the gate arm.

## Run an evaluation with the gate

1. Use a case that declares an acceptance check under `inputs.acceptance`.
2. Start Satyrn Agent through Satyrn Evals with one or both gate flags:

   ```bash
   uv run --frozen satyrn-evals run \
     --case agentclinic-workshop-01-complaints-board-lp5c-acceptance \
     --provider nono --agent satyrn-agent \
     --arm "LP5c acceptance gate" \
     --require-verification --acceptance-goal \
     --host-profile <host-profile.json> \
     --model-profile <model-profile.json> \
     --run-root <fresh-run-root> --runs 1
   ```

3. Use the same case with no gate flags for the matched control arm.
4. Pi refuses `--require-verification` and `--acceptance-goal`.
5. A case without an acceptance declaration is refused when a gate flag is on.

Satyrn Evals supplies the case acceptance declaration to Satyrn Agent as
`--acceptance-file PATH`, `--acceptance-sha256 HEX`, and repeated
`--acceptance-command=TOKEN` flags. The Satyrn Agent process also accepts
`--require-verification` and `--acceptance-goal` directly. An acceptance
control arm receives the declaration flags and no gate flags.

## Evidence

The public record adds the policy to `configuration.runtime` and to
`effective_sha256` when a gate flag is on. The runtime block is
`acceptance_verification` and holds `require_verification`, `acceptance_goal`,
`verification_max_attempts`, `goal_output_retries`, `acceptance_file`,
`acceptance_sha256`, `acceptance_command_sha256`, and
`acceptance_timeout_seconds`.

The record adds capability ids for the gate. The arm registers
`acceptance_verification_hooks`, `require_verification`, and `acceptance_goal`
when the matching policy flag is on. The default-off path keeps its existing
configuration hash and capability list.

Each `acceptance_check` trace event records the approved launch digest
`approved_sha256`, the digest before the command `acceptance_sha256_before`,
and the digest after the command `acceptance_sha256_after`. A new public
record also holds `workspace.launch_sha256` and `workspace.final_sha256` for
the launch and final workspace files. These digests stay separate.

The trace and metrics record these event counts:

- `verification_redirects` and `completion_unverified`.
- `acceptance_checks`, `acceptance_check_failures`, and
  `acceptance_check_timeouts`.
- `goal_accepts`, `goal_rejections`, and `goal_exhaustions`.

A gate earns no credit when its event count is zero or its capability is not
registered. A trial with no gate event is mechanism absence.

The Localpowers scorecard entry schema version 4 adds the runtime acceptance
policy and these event counts. Old entries keep null values.

Report fixed-sample and valid-only rates side by side. Invalid trials stay in
the fixed denominator.

## Limits

The gate runs inside the agent sandbox. It cannot examine hidden grader files.

Pi support is not in this cycle.

Loop recovery and tool budgets are separate work in LP.5d.

Results apply to one case, one model, and one host until a preregistered run
shows more.

The installed ds4-py pin rejects capability instruction parts. Satyrn Agent
maps the `RequireVerification` redirect to a conversation-scope system prompt
part so the pinned ds4-py renders it.


## Measured result

The preregistered 24-slot block ran on the plain base case and the shared
public acceptance case variant. All 24 slots wrote a record, no record is
missing, and all 24 configuration checks pass.

| Measure | Base control | Acceptance control | Acceptance gate |
| --- | ---: | ---: | ---: |
| Fixed-sample valid passes | 2/8 | 2/8 | 5/8 |
| Valid-only passes | 2/7 (`n_valid=7`) | 2/5 (`n_valid=5`) | 5/6 (`n_valid=6`) |
| False completions | 5 | 3 | 1 |
| Gate false accepts | 0 | 0 | 1 |
| Invalid records | 1 | 3 | 2 |
| Total tokens median (all / valid) | 28,024 / 27,401 | 40,178 / 20,865 | 39,909 / 32,650 |
| Wall median (all / valid) | 250.8s / 213.5s | 371.8s / 179.0s | 307.1s / 237.2s |

The gate arm has one `verification_redirect`, seven accepted acceptance
checks, no check failures, timeouts, digest failures, Goal rejections, or
Goal exhaustions. The preregistered decision rule is positive: all
configuration checks pass, the gate arm has three more fixed-sample valid
passes than the matched acceptance control, it has fewer false completions,
and a gate event exists.

The result has these limits. The only gate event is one verification redirect;
Goal never rejected an output. The gate arm has one gate false accept where a
`models/` package shadowed `models.py` for the public check. Cost medians are
mixed between all records and valid records. The block gives descriptive
deltas only for this case, model, and host. The full record is in the
[LP.5c results](research/2026-12-28-lp5c-acceptance-verification-results.md).

A preflight identity transcription error caused a false halt after slot 1.
Slot 1 stayed in the sample. Future preflight identity files are generated
from qualified case manifests and loaded case data with
`satyrn-evals preflight-identity`. Localpowers runner freezes the schedule and
compares the observed record with every completed slot. The runner now
requires the full identity evidence, including weights, profiles, native
library, installed sources, tools and sampling. In slot 18, the public
acceptance check passed and Goal accepted before the only verification
redirect. The redirect did not repair a failed check or a defect.
