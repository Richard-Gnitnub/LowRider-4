---
name: lr4-regression
description: Write, run and review repeatable offline LowRider 4 engineering checks, diagnose failures, and assemble exact-candidate release evidence.
---

# Engineering regression and review

1. Read the applicable requirement and current state. Identify the observable result, acceptance tolerance, exact input, affected layers and a credible way to disprove success. Use actual geometry, motion, measurements or retained evidence for engineering assertions.
2. Start with the nearest existing check. Use plain Python with explicit units and inputs. Add deterministic automation where the task recurs or the acceptance proof needs it. Preserve exact source and candidate identifiers. Keep tests offline and deterministic.
3. Add a focused negative control for a confirmed defect or a critical new check. Use a disposable copy, change one fact and assert the intended rejection. Preserve the original failure and run it again after repair. Classify failures by input, implementation, verifier, environment or missing evidence.
4. Run the affected commands in [the development guide](../../../docs/development.md). Retain Git commit and tree, tool versions, input hashes, scope, requirement IDs, check results, limitations and physical qualification state. Mark omitted or missing mandatory evidence using the correct project state.
5. Review the full diff, raw results and published files. Look for dropped requirements, weakened assertions, unexpected changes, incorrect units, stale hashes, private data and untrusted input crossing archive, path or process boundaries. Use independent review when available and preserve the first verdict before repairing findings.
6. For release review, freeze the candidate and its evidence. Guard against skipped mandatory checks, incomplete verification, changed baselines and expired evidence. Refer Level 3 decisions to the owner through the repository workflow.
