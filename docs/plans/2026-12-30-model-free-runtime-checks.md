# Model-free runtime checks implementation plan

**Goal:** Prepare model-free environment and runtime checks for the next CUDA
baseline.

**Design:** [model-free runtime checks design](../specs/2026-12-30-model-free-runtime-checks-design.md)

**User documentation:**

- [Model-free runtime checks](../qualification-checks.md)

- Status: proposed
- Date: 2026-12-30
- Cycle: Model-free runtime checks

## Tasks

- [x] Add `scripts/model-free-runtime-checks.py` with environment, runtime,
      tool-allowlist, minimal-plugin, and wrap-up checks.
- [x] Add focused tests for workspace checks and failure reporting.
- [x] Run the command against the local Agent environment and a fixture
      workspace.
- [x] Run the quality gate and strict site build.

## Result

The script records interpreter and package origins, home test, offline cache,
in-process request, lockfile stability, generated files, installed package
sources, ds4-py source comparison, minimal Pax plugins, Coder loop-detector and
wrap-up settings, tool allowlist names, and the request-limit wrap-up probe.

The Agent environment probe passed after the reviewed local ds4-py at `caa0efa`
was installed. The probe also detected that a frozen sync had restored the
locked `fb813a8` ds4-py package, which failed the source comparison as intended.
The complaints-board workspace pass recorded the documented command, home test,
offline check, and in-process request. Bare `python` was absent and bare
`python3` selected the host interpreter. The fixture workspace probe passed and
the failing home-test case returned exit code 1. The plan stays active until
review and integration.
