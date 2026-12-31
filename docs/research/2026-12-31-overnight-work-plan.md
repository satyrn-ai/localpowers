# Overnight work plan (2026-12-31 UTC)

- Date: 2026-12-31
- Window: about 02:00 to 10:00 UTC.
- Authority: owner pre-authorized GPU use during the 8-hour block with a total
  cap of `$20`; fix flaws and continue without stopping while safe and within
  the cap. Do not push or file GitHub issues.
- Current state: M-04 MR-1 implementation is integrated; first screen and first
  rerun both invalid. Final retry-feedback/framework-note repair is at ds4-py
  `c22e0a4` with archive SHA-256
  `455f517fcd4fd28063b24e51dd25fac32887b040c6cc88223fdd5164c34edbe2`.
- GPU plan:
  1. Finish the running C1 control from the previous rerun and delete its pod.
  2. Run the fixed-stack C1/G1 screen under its frozen preregistration.
  3. If valid, preregister and run a larger-n M-04 MR-1 confirmation in
     parallel waves within the `$20` overnight cap.
  4. If a flaw appears, diagnose and repair locally, qualifiy, then continue
     with a fresh preregistered block. Keep invalid blocks separate.
- Local parallel work while pods run: prepare MR-2 replay evidence and
  preregistration, and prepare the next M-05 planning notes without paid M-05
  slots until its own preregistration and gate exist.
- Evidence and cleanup: retrieve each block's evidence, verify hashes, delete
  pods after retrieval, record results, and check zero live pods when the
  overnight window ends.
