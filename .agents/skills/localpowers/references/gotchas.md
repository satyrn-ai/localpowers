# Gotchas

Failures that do not announce themselves, from the records in this repository.

- **A local-only hash is not a citation.** `implemented locally at <hash>` reads as evidence
  to you and as nothing to a reviewer. Name the branch and commit that exist on a remote, or
  say plainly that the work is local only.
- **The roadmap row outruns its own cell.** Long status cells accumulate reruns. When a row
  carries several screens, make sure the status column states the current state, not the last
  one you appended.
- **A repair changes what an earlier block measured.** A runtime or binder fix under a shared
  dependency gives the stack a new identity. Historical blocks keep their recorded identities;
  a fresh control on the new stack is required before the next claim, and comparing across
  identities needs to be said out loud.
- **A mechanically invalid slot still counts.** A timeout, request limit or bind fault makes
  the trial invalid, not absent. Drop it from valid-only fractions and keep it in the planned
  denominator; report both.
- **A launched trial cannot be un-launched.** A run started in error stays in the record as a
  protocol deviation. Do not delete it to tidy the block.
- **The public check and the hidden grader can read different files.** A submission that
  imports `models` and a grader that reads `models.py` by path are not the same contract.
  Qualify both before you trust a pass.
- **A gate that accepts is not proof of safety.** One trial passed the public check and the
  acceptance goal, then failed the hidden grader. Record the false accept; do not smooth it
  into a remedy result.
- **Sampling defaults can hide in a patch.** A native patch seeded a presence window that was
  live on both arms of a comparison. Compare the effective runtime values you measured, not
  the profile you intended to apply.
- **A sandbox permission is part of the measurement.** A sequence child process without
  `/proc/self` made a smoke trial invalid. State the environment contract instead of widening
  it quietly.
- **Adding a page to `docs/` publishes it.** A note you meant for internal use needs
  `exclude_docs` or a location outside `docs_dir`, and every public page needs its `nav`
  entry in `zensical.toml`.
- **A moved plan leaves broken links behind.** When a plan goes to `docs/plans/archive/`,
  update every link that pointed at the old path and check the relative links inside the file.
- **Windows needs WSL2 for the gate.** devenv and the hooks do not run natively here; run them
  in WSL2 rather than improvising a second toolchain on Windows.
