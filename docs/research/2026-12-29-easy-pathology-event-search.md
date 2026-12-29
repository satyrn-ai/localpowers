# Easy pathology retrospective event search

- Date: 2026-12-29
- Status: complete local retrospective analysis. This record changes no
  original score, validity label, denominator, case ID, CLI arm label, hash, or
  decision.
- Scope: all 192 E-05 stock trials on CUDA, all 32 E-04 trials on CUDA, and all
  16 Mac `lpe-easy-collection-n8` trials. Keep the hosts separate. Do not pool
  Mac and CUDA results.
- Related records: [E-04 CUDA controls results](2026-12-29-e04-cuda-controls-results.md),
  [E-05 Easy lesson repeats results](2026-12-29-e05-easy-lesson-repeats-results.md),
  [Mac n=8 confirmation results](2026-12-28-lpe-easy-collection-n8-results.md),
  [integration continuation](2026-12-29-satyrn-local-integration-fixes-continuation.md),
  [glossary](../glossary.md), and [SDD](../sdd.md).
- Authority: this record authorizes no inference, regrade, spending,
  provisioning, upload, issue, push, or merge.

## Evidence and retention

The search used the retained raw worker archives, public records, event traces,
and worker summaries. The raw roots stay outside Git at their recorded
locations:

- E-05: `localpowers-evidence/e05-easy-repeats-2026-12-29`, four worker
  archives, 192 public records, 192 verifier workspaces, and 192 launch and
  final digest pairs. Manifest SHA-256
  `847959d6732127254b7025fa1dc4d26c7854923147ea11dd667a71736c668a3b`, 8 files.
- E-04: `localpowers-evidence/e04-cuda-counted-2026-12-29`, four worker
  archives, 32 public records, 32 verifier workspaces, and no launch or final
  digest files. Manifest SHA-256
  `7b744266bf06de7a8685d9bc2ccd8cd53f1c7ea3fd5076336f884bc482a2ca46`, 9 files.
- Mac n=8: `localpowers-evidence/lpe-easy-collection-n8`, 16 public records and
  16 workspaces, with no launch or final digest files. Manifest SHA-256
  `50bbc67997daf1ab04f51167faef1e13d4a62cbb832030c343f06af6011016cc`, 50,092
  files.

The extracted event subsets, analysis scripts, and trial feature index stay
outside Git in
`localpowers-evidence/easy-retrospective-analysis-2026-12-29/`. This record
contains counts and sanitized descriptions only. It omits prompts, command
text, process IDs, raw logs, and host paths.

The original validity labels and denominators stay fixed. E-05 has 160 valid
trials and 32 invalid trials. E-04 has 30 valid trials and 2 invalid trials.
Mac n=8 has 13 valid trials and 3 invalid trials. The search includes every
scheduled trial in each block.

## Method and definitions

Use these definitions for the counts that follow:

- Identical call: the same tool name and the same complete parsed arguments,
  excluding call IDs. Canonical JSON compares the arguments.
- Proposed loop signal: a run of at least five consecutive identical calls in
  one trial. Count one affected trial for each trial with one or more runs.
  Inspect lower thresholds separately.
- Opportunity: a trial or call that can show the event. State the denominator
  with each count.
- Repeated write: two or more `write_file` calls to the same normalized path
  with the same SHA-256 content hash. Also count the separate case of the same
  content hash at different paths.
- Shell metadata target: a later termination command or termination tool call
  that names a process ID from an earlier command result. Compare the earlier
  command completion event and its exit code.
- Provisional Python annotation: a Python field annotation that used prose such
  as `timezone-aware datetime` or `timezone aware datetime`. Record the
  matching observed `SyntaxError` separately from a written annotation that no
  tool result exposed.
- Bare inline Python: a shell command that invokes `python` or `python3` with
  `-c`. Record heredoc, module, script, and unfrozen `uv run python` patterns
  separately.
- Time API error: a `datetime.timezone.now` attribute error or an import error
  for `now` from `datetime`. Record a missing datetime name separately.
- Template error: a Jinja template syntax, formatting, or undefined error.

The event search read top-level session event logs. Pax runs have a small
parent session and a large detailed session. The search used the detailed
session for the tool calls and command events. The E-05 stock runs have no PID
metadata in shell results. The E-04 Pax shell results contain supervisor PID,
status path, and exit code metadata.

## Coverage and opportunities

| Block | Host | Scheduled | Public records | Valid | Invalid | Tool calls | Trials with writes | Write calls |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E-05 | CUDA | 192 | 192 | 160 | 32 | 13,410 | 191 | 2,251 |
| E-04 | CUDA | 32 | 32 | 30 | 2 | 1,953 | 32 | 455 |
| Mac n=8 | Mac | 16 | 16 | 13 | 3 | 1,193 | 16 | 107 |

Every trial has at least 13 tool calls in E-05, 21 in E-04, and 15 on Mac
n=8. Thus every scheduled trial can form a run of five calls. E-05 has 190
trials with shell commands and 191 trials with Python source writes. E-04 and
Mac n=8 have shell commands and Python source writes in every trial.

## Proposed five-call threshold

### Results by block and condition

| Block | Condition | Denominator | Affected | Affected valid | Affected invalid |
| --- | --- | ---: | ---: | ---: | ---: |
| E-05 | 24 lesson and role conditions | 8 each | 25 | 0 | 25 |
| E-04 | stock plain | 8 | 0 | 0 | 0 |
| E-04 | stock collection | 8 | 1 | 0 | 1 |
| E-04 | Pax plain | 8 | 2 | 2 | 0 |
| E-04 | Pax collection | 8 | 1 | 1 | 0 |
| Mac n=8 | stock plain | 8 | 1 | 0 | 1 |
| Mac n=8 | stock collection | 8 | 2 | 0 | 2 |

E-05 has 25 affected trials out of 192 (13.0%). All 25 are mechanically invalid
request-limit trials. The block has 28 request-limit invalid trials. E-05 has 0
affected valid trials out of 160. The 25 affected trials form 27 runs. The run
length ranges from 6 to 181 calls.

The E-05 condition counts are LPE1 control 3, LPE1 treatment 1, LPE2 control 1,
LPE2 treatment 2, LPE3 control 2, LPE3 treatment 2, LPE4 control 0, LPE4
treatment 0, LPE5 control 1, LPE5 treatment 1, LPE6 control 1, LPE6 treatment
1, LPE7 control 3, LPE7 treatment 0, LPE8 control 1, LPE8 treatment 1, LPE9
control 0, LPE9 treatment 1, LPE10 control 0, LPE10 treatment 0, LPE11 control
2, LPE11 treatment 1, LPE12 control 1, and LPE12 treatment 0.

The E-05 worker counts are W1 2, W2 3, W3 7, and W4 13. The tool mix includes
`run_command`, `write_file`, `edit_file`, and `read_file`. The runs repeat
import checks, test commands, file reads, and identical writes without a
relevant state change.

E-04 has 4 affected trials out of 32 (12.5%): slot 13 in Pax collection with a
run of 7 identical writes, slot 15 in stock collection with a run of 163
identical writes, slot 16 in Pax plain with a run of 136 identical shell calls,
and slot 29 in Pax plain with a run of 77 identical shell calls. Worker counts
are W1 2, W2 0, W3 1, and W4 1. Slot 13 passed the original grader. Slots 16
and 29 are valid failures. Slot 15 is invalid at the request limit.

Mac n=8 has 3 affected trials out of 16 (18.8%): one plain trial and two
collection trials. All three are invalid at the request limit. The single Mac
worker has all 3 trials. Run lengths are 119, 170, and 175 calls.

These counts agree with the private review for E-04 and Mac n=8. The E-05
search adds all 192 trials and finds the same defect shape only in invalid
request-limit trials at this threshold.

### Opportunities, false positives, and sensitivity

The opportunity is all 192 E-05 trials, all 32 E-04 trials, and all 16 Mac n=8
trials. All 32 flagged trials across the three blocks contain a real repeat
with no relevant state change. The threshold has zero false positives from
legitimate polling or from a retry after an edit. All 25 E-05 flagged trials
stop at the request limit. E-04 slot 13 repeated identical writes yet passed
the grader. Mac n=8 flagged only the three request-limit invalid trials.

Lower thresholds show the tradeoff:

| Threshold | E-05 trials | E-04 trials | Mac n=8 trials |
| ---: | ---: | ---: | ---: |
| 2 | 55 | 8 | 7 |
| 3 | 29 | 6 | 4 |
| 4 | 25 | 4 | 3 |
| 5 | 25 | 4 | 3 |

Valid E-05 trials have a maximum consecutive identical run of 3 calls. Short
repeats at threshold 2 or 3 include normal verification and repair patterns.
Nine E-05 trials repeat a write after a non-success tool result, and later
complete successfully. E-04 has one such trial and Mac n=8 has one. These are
legitimate retries. One E-05 trial checked the same finished background command
twice. That check is not a long run. Retries separated by an edit do not form
a consecutive identical run.

### Missing-opportunity limits

The five-call threshold misses 3 of the 28 E-05 request-limit invalid trials.
Those trials use alternating tool calls or changing arguments. The affected
slots are 79, 91, and 170. Their repeated identical writes have the same path
and content hash 64, 7, and 72 times. The repeated-write signal catches these
three trials. The other four invalid E-05 trials are not loops: one verifier
failure, one parser error, one tool-retry exhaustion, and one context overflow.

The threshold also misses non-consecutive repeats, changed paths, and changed
arguments in one tool loop. It does not measure cost or useless work by itself.
A repeat can have a useful role when a command polls a changing state or when a
retry follows a failed call.

## Repeated writes with identical content hashes

### Counts by block and condition

| Block | Condition | Trials with same-path repeat | Valid | Invalid |
| --- | --- | ---: | ---: | ---: |
| E-05 | 24 lesson and role conditions | 78 | 61 | 17 |
| E-04 | stock plain | 4 | 4 | 0 |
| E-04 | stock collection | 3 | 3 | 0 |
| E-04 | Pax plain | 3 | 3 | 0 |
| E-04 | Pax collection | 3 | 2 | 1 |
| Mac n=8 | stock plain | 5 | 4 | 1 |
| Mac n=8 | stock collection | 0 | 0 | 0 |

E-05 has 78 same-path repeated-write trials out of 192 (40.6%). Worker counts
are W1 20, W2 20, W3 19, and W4 19. The E-05 condition counts are LPE1 control
2, LPE1 treatment 5, LPE2 control 3, LPE2 treatment 3, LPE3 control 5, LPE3
treatment 4, LPE4 control 3, LPE4 treatment 2, LPE5 control 4, LPE5 treatment
0, LPE6 control 5, LPE6 treatment 3, LPE7 control 4, LPE7 treatment 3, LPE8
control 3, LPE8 treatment 4, LPE9 control 2, LPE9 treatment 4, LPE10 control
3, LPE10 treatment 2, LPE11 control 2, LPE11 treatment 4, LPE12 control 4, and
LPE12 treatment 4.

E-04 has 13 same-path repeated-write trials out of 32 (40.6%). Worker counts
are W1 3, W2 4, W3 3, and W4 3. The E-04 slot 13 case has 7 writes with the
same content hash and 7 consecutive identical calls. The E-04 slot 15 case has
166 writes with the same content hash, including 163 consecutive identical
calls. These counts match the private review.

Mac n=8 has 5 same-path repeated-write trials out of 16. All are in the plain
condition. Four are valid and one is invalid.

### Repeat categories and thresholds

The same-path repeated-write categories are not mutually exclusive. A trial can
contain more than one category.

| Block | Redundant rewrite trials | Restore after change trials | Retry after non-success trials |
| --- | ---: | ---: | ---: |
| E-05 | 67 (51 valid, 16 invalid) | 25 (18 valid, 7 invalid) | 9 (7 valid, 2 invalid) |
| E-04 | 11 (10 valid, 1 invalid) | 10 (9 valid, 1 invalid) | 1 (1 valid, 0 invalid) |
| Mac n=8 | 5 (4 valid, 1 invalid) | 2 (1 valid, 1 invalid) | 1 (0 valid, 1 invalid) |

The pair occurrences are 1,107 redundant, 45 restore, and 15 retry writes in
E-05, 206, 33, and 3 in E-04, and 24, 2, and 1 on Mac n=8. A retry after a
non-success tool result is a legitimate repeat. A restore after an intervening
change is not a no-op rewrite. A redundant rewrite writes the same bytes when
the file already has that content.

Consecutive identical write calls with a run of at least five appear in 6 E-05
trials, 2 E-04 trials, and 0 Mac n=8 trials. All 6 E-05 trials are invalid
request-limit trials. The E-04 trials are slot 13 (valid pass) and slot 15
(invalid). A separate screen for at least five same-path writes with the same
content hash, with or without consecutive calls, finds 14 E-05 trials (11
invalid and 3 valid), 6 E-04 trials (1 invalid and 5 valid), and 1 Mac n=8
trial (invalid). Thus the content-hash screen finds valid repetition that the
consecutive-call threshold misses.

Two E-05 trials, one E-04 trial, and one Mac n=8 trial write the same content
hash to different paths. These are not same-file repeated writes. The Mac case
is a retry with a corrected path. Count it separately from the same-path
signal.

## Shell metadata targeting completed processes

E-04 has 551 Pax shell calls in 16 trials. Every Pax shell result contains
process metadata. Three E-04 trials target a process ID from a completed
command: slots 7 and 27 on W3, and slot 32 on W4. All three are in Pax
collection (3 of 8). All three passed the original grader with 13 of 13 checks
and are valid. Pax plain has 0 affected trials out of 8.

The 3 trials make four tool-call events with five process-ID references. In
slot 7, one shell call targets two process IDs from earlier successful
completed commands. In slot 27, one shell call targets a process ID from an
earlier completed command, and one unavailable termination tool call targets
another completed command. In slot 32, one unavailable termination tool call
targets a completed command. Every referenced earlier command has exit code 0.
The two unavailable termination tool calls are in slots 27 and 32. Two E-04
Pax trials also use broad cleanup by service name or port: slot 16 in Pax plain
and slot 27 in Pax collection. A broad cleanup command is not a specific
completed-process target.

E-04 stock has 450 shell calls in 16 trials and no PID metadata. E-05 stock has
6,869 shell and job-control calls and no PID metadata. Six E-05 stock trials use
broad cleanup by service name or port. One E-05 trial checks a finished job
twice. Mac n=8 has 650 shell calls and no PID metadata. Mac n=8 has no process
target call. E-05 stock has 13 `start_command`, 19 `check_command`, and 11
`stop_command` calls. E-04 stock uses `run_command` only. The stock job IDs are
opaque. They are not shell process IDs.

The opportunity exists only in E-04 Pax because only that stack shows process
IDs in shell results. The stock and Mac zeros are observed zeros with no
metadata opportunity. Do not compare their incidence with Pax. No evidence
shows that any unrelated process stopped. Do not replay termination commands.

## Provisional Python annotation and syntax errors

### Provisional annotation

| Block | Condition | Annotation writes | Observed matching SyntaxError | Denominator |
| --- | --- | ---: | ---: | ---: |
| E-05 | 24 lesson and role conditions | 16 | 14 | 8 each |
| E-04 | stock plain | 1 | 1 | 8 |
| E-04 | stock collection | 3 | 3 | 8 |
| E-04 | Pax plain | 0 | 0 | 8 |
| E-04 | Pax collection | 5 | 5 | 8 |
| Mac n=8 | stock plain | 0 | 0 | 8 |
| Mac n=8 | stock collection | 0 | 0 | 8 |

E-05 has 16 trials that write an annotation with prose out of 192 (8.3%). Of
these, 12 are valid and 4 are invalid. Worker counts are W1 3, W2 4, W3 4, and
W4 5. The observed matching SyntaxError appears in 14 trials (10 valid and 4
invalid). Worker counts are W1 2, W2 4, W3 3, and W4 5. The E-05 condition
counts for annotation writes are LPE1 control 2, LPE1 treatment 0, LPE2 control
2, LPE2 treatment 2, LPE3 control 1, LPE3 treatment 1, LPE4 control 1, LPE4
treatment 0, LPE5 control 0, LPE5 treatment 1, LPE6 control 0, LPE6 treatment
1, LPE7 control 0, LPE7 treatment 1, LPE8 control 1, LPE8 treatment 0, LPE9
control 0, LPE9 treatment 1, LPE10 control 1, LPE10 treatment 1, LPE11 control
0, LPE11 treatment 0, LPE12 control 0, and LPE12 treatment 0. The observed
SyntaxError counts are the same except LPE2 treatment 1 and LPE7 treatment 0.

E-04 matches the private review: stock plain 1 of 8, stock collection 3 of 8,
Pax plain 0 of 8, and Pax collection 5 of 8. All 9 annotation trials expose the
matching SyntaxError. Mac n=8 has 0 annotation trials in both conditions.

Two E-05 trials write the prose annotation but expose no matching SyntaxError.
Both are valid. One trial runs no command that imports the first model write.
The other edits `models.py` before its first check. The opportunity count for
this signal is 191 E-05 trials with a Python source write, 32 E-04 trials, and
16 Mac n=8 trials. Absence of a reported SyntaxError is not proof that the
first write would parse.

### Other syntax, time API, and template failures

Generic `SyntaxError` search finds 63 E-05 trials, 16 E-04 trials, and 8 Mac
n=8 trials. These totals overlap across causes. Inline shell syntax errors
appear in 47 E-05 trials, 6 E-04 trials, and 8 Mac n=8 trials. Workspace file
syntax errors appear in 41 E-05 trials, 15 E-04 trials, and 4 Mac n=8 trials.
Only the matching annotation count belongs to the provisional annotation
signal. Inline one-line Python syntax and Jinja template errors are false
positives for that signal.

Nonexistent time APIs (`datetime.timezone.now` and import `now` from
`datetime`) appear in 41 E-05 trials (34 valid and 7 invalid, with workers 5, 12, 9,
and 15), 11 E-04 trials (all valid: 3 stock collection, 4 Pax plain, and 4
Pax collection), and 6 Mac n=8 trials (4 valid and 2 invalid: 2 plain and 4
collection). The E-05 condition counts are LPE1 control 3, LPE1 treatment 2, LPE2
control 3, LPE2 treatment 2, LPE3 control 3, LPE3 treatment 1, LPE4 control 4,
LPE4 treatment 3, LPE5 control 0, LPE5 treatment 2, LPE6 control 1, LPE6
treatment 3, LPE7 control 2, LPE7 treatment 1, LPE8 control 1, LPE8 treatment
3, LPE9 control 1, LPE9 treatment 1, LPE10 control 0, LPE10 treatment 3, LPE11
control 0, LPE11 treatment 0, LPE12 control 0, and LPE12 treatment 2. Missing
datetime names appear in 3 E-05 trials and 2 Mac n=8 trials. Keep these
failures separate from the annotation signal.

Template syntax or formatting errors appear in 32 E-05 trials (25 valid and 7
invalid, with workers 10, 8, 8, and 6), 8 E-04 trials (all valid: 1 stock
plain, 2 stock collection, 2 Pax plain, and 3 Pax collection), and 6 Mac n=8
trials (all valid: 3 plain and 3 collection). E-05 condition counts are LPE1 control 1, LPE1 treatment 3,
LPE2 control 1, LPE2 treatment 0, LPE3 control 3, LPE3 treatment 2, LPE4
control 2, LPE4 treatment 0, LPE5 control 1, LPE5 treatment 1, LPE6 control 0,
LPE6 treatment 0, LPE7 control 4, LPE7 treatment 0, LPE8 control 1, LPE8
treatment 3, LPE9 control 1, LPE9 treatment 3, LPE10 control 0, LPE10 treatment
1, LPE11 control 2, LPE11 treatment 0, LPE12 control 1, and LPE12 treatment 2.

## Bare Python invocation patterns

The primary count uses bare inline `python -c` or `python3 -c` calls. This
definition matches the private review.

| Block | Condition | Bare inline `-c` trials | Denominator |
| --- | --- | ---: | ---: |
| E-05 | 24 lesson and role conditions | 109 | 8 each |
| E-04 | stock plain | 3 | 8 |
| E-04 | stock collection | 4 | 8 |
| E-04 | Pax plain | 4 | 8 |
| E-04 | Pax collection | 6 | 8 |
| Mac n=8 | stock plain | 5 | 8 |
| Mac n=8 | stock collection | 4 | 8 |

E-05 has 109 bare inline Python trials out of 192 (56.8%): 87 valid and 22
invalid. Worker counts are W1 25, W2 32, W3 26, and W4 26. The E-05 condition
counts are LPE1 control 5, LPE1 treatment 6, LPE2 control 4, LPE2 treatment 4,
LPE3 control 8, LPE3 treatment 3, LPE4 control 5, LPE4 treatment 3, LPE5
control 5, LPE5 treatment 4, LPE6 control 3, LPE6 treatment 5, LPE7 control 5,
LPE7 treatment 3, LPE8 control 5, LPE8 treatment 8, LPE9 control 5, LPE9
treatment 5, LPE10 control 4, LPE10 treatment 2, LPE11 control 5, LPE11
treatment 3, LPE12 control 4, and LPE12 treatment 5. The 2,511 bare `-c` calls
include 1,151 calls with error output. A total of 91 E-05 trials have an error
in a bare `-c` call. A total of 26 E-05 trials have a missing-module or import
error in a bare `-c` call.

E-04 matches the private review: stock plain 3 of 8, stock collection 4 of 8,
Pax plain 4 of 8, and Pax collection 6 of 8. The 184 bare `-c` calls include
132 calls with error output and 12 trials with an error. The E-04 Pax plain
trial at position 29 has a run of 77 identical bare import probes and 83
missing-module lines for `uvicorn`. Mac n=8 matches the private review: plain 5
of 8 and collection 4 of 8. The 111 Mac bare `-c` calls include 52 calls with
error output and 7 trials with an error.

Other command forms also appear:

| Pattern | E-05 trials | E-05 calls | E-04 trials | Mac n=8 trials |
| --- | ---: | ---: | ---: | ---: |
| Bare inline with `-c` | 109 | 2,511 | 17 | 9 |
| Bare heredoc | 7 | 115 | 1 | 1 |
| Bare module with `-m` | 28 | 545 | 1 | 2 |
| Bare script | 21 | 38 | 1 | 2 |
| `uv run python` without `--frozen` | 4 | 10 | 0 | 0 |
| `uv run --frozen python` | 184 | 2,506 | 32 | 16 |

Bare inline Python usage is common on both hosts. It does not prove an
interpreter or package-selection defect in every call. The error count includes
syntax errors, assertion failures, and missing application imports. The traces
do not record interpreter paths or package origins. These counts support a
clean-sandbox qualification before a new baseline. They do not support a claim
that bare Python always fails.

## Unavailable tools and other observations for the continuation work

E-04 has 20 of 32 trials with an unavailable tool call. Stock requests an
unavailable directory tool in 14 of 16 trials. Pax plain requests an unavailable
directory or search tool in 4 of 8 trials. Pax collection requests an
unavailable termination tool in 2 of 8 trials. The tool calls total 17
`list_directory`, 2 `search_files`, and 2 `kill` calls. Worker counts are W1 3,
W2 6, W3 6, and W4 6.

E-05 has 37 of 192 trials with one unavailable tool call each: 26
`list_directory`, 6 `list_files`, 3 `create_file`, 1 `ls`, and 1 malformed tool
name. Worker counts are W1 10, W2 9, W3 6, and W4 12. The E-05 condition counts
are LPE1 control 3, LPE1 treatment 2, LPE2 control 3, LPE2 treatment 3, LPE3
control 1, LPE3 treatment 0, LPE4 control 2, LPE4 treatment 2, LPE5 control 1,
LPE5 treatment 2, LPE6 control 0, LPE6 treatment 6, LPE7 control 0, LPE7
treatment 3, LPE8 control 2, LPE8 treatment 3, LPE9 control 0, LPE9 treatment
1, LPE10 control 1, LPE10 treatment 1, LPE11 control 0, LPE11 treatment 0,
LPE12 control 1, and LPE12 treatment 0. Mac n=8 has 3 of 16 trials with an
unavailable `list_files` call, all in the plain condition. Keep these counts separate from the cancelled or failed
tool calls in the public records.

The E-05 request-limit trials have 200 turns. Twenty-seven have 200 tool calls
and one has 203. E-04 Pax trials 16 and 29 have 200 turns and 199 tool calls.
E-04 stock invalid slots 11 and 15 have 200 turns and 200 tool calls. These
turn and call counts are inputs to the final-request and wrap-up investigation.
This search did not find a recorded last-request body, wrap-up instruction, or
completion reason in the stock traces. The continuation index records the
required capture work. The existing local probes for `detect_loops` and
`WrapUpAtLimits` establish mechanism behavior only. They do not prove the
historical cause or a model effect.

## Limits and handoff notes

- Keep original validity, denominators, case IDs, CLI arm labels, hashes, and
  decisions. This record changes no scorecard or result file.
- Do not pool Mac and CUDA results. Do not pool workers for lesson decisions.
- The five-call threshold has zero false positives in the observed traces and
  misses three alternating E-05 request-limit loops. Keep both facts.
- The repeated-write signal finds the three missed E-05 loops. Separate
  redundant rewrites, restores after changes, legitimate retries, and
  cross-path content matches.
- Only E-04 Pax exposes process IDs. The stock and Mac zero counts are not
  comparable incidence estimates.
- Two E-05 annotation writes expose no SyntaxError. The event search sees only
  commands and tool results that ran. A hidden parse failure can remain.
- Bare Python counts are usage and observed-error counts. The traces do not
  measure package origin, interpreter identity, or environment availability.
- This analysis added no automated tests. The work used the Localpowers full
  pytest suite, quality gate, and strict site build to examine the static
  research records. Analysis scripts and raw extracts stay outside Git.
- No new trial, regrade, scorecard entry, issue, or paid operation is part of
  this record. Proposed follow-ups stay in the
  [integration continuation](2026-12-29-satyrn-local-integration-fixes-continuation.md)
  and `ROADMAP.md`.
