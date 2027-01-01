# Evidence-first agent workflows: a follow-up source review
January 2, 2027

## What was reviewed
A public repository inventory retrieved from the GitHub API identified 14 repositories with pushes since January 2026, including four forks. A push date is not evidence of original contribution. Public availability is not a license to reuse every asset. The review concentrated on source-backed, transferable engineering practices rather than collecting frameworks.

Primary sources:
- [Noodle, v0.1.5](https://github.com/poteto/noodle/releases/tag/v0.1.5) and [main at the reviewed revision](https://github.com/poteto/noodle/tree/82d2921c52370f23f29086de81ccfb600939c037)
- [Pstack in Cursor's official plugins repository](https://github.com/cursor/plugins/tree/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack), [Brainmaxxing](https://github.com/poteto/brainmaxxing/tree/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc), [How](https://github.com/poteto/how/tree/b1ef42969ea7a2bb50aa26c2480274828a0385e7), [verification example](https://github.com/poteto/verification-skill-example)
- [Grok AAA Experiments](https://github.com/poteto/grok-5-aaa-experiments/tree/0a1238da2c236dcc0eb32c5e5d9323e6dbff91c9), [Hiring Without Whiteboards](https://github.com/poteto/hiring-without-whiteboards)
- Upstream projects [Oxc](https://github.com/oxc-project/oxc), [React](https://github.com/react/react), [StyleX](https://github.com/meta/stylex)

## Durable lessons
1. Separate evidence collection, planning, approval, execution, and verification. A completion report is not a verified artifact.
2. Treat missing or partly parsed external inputs as incomplete evidence, not an empty work queue.
3. Make each stage testable, and distinguish read-only analysis from changes in external state.
4. Parallelize only independent workloads with distinct artifacts and ownership.
5. Use an explicit budget and a bounded retry policy. A cooldown, UI lock, or orchestration mode is not a security boundary or a hard budget.
6. Bind a proposed state change to a revision, operation identifier, and artifact digest. On retry, check current state before acting.
7. A durable event log is useful only if its ordering, completeness, provenance, and retention limits are understood.
8. Compare candidate outputs with the same input and measurable criteria. A failed or missing candidate is not a fabricated score.
9. For dynamic rendering, control time and camera independently, preserve a repeatable sample, and invalidate temporal state after discontinuities. Distinguish a live render from a fallback recording.
10. For prompt-driven media, preserve identity and continuity constraints, specify a motivated action and visible evidence, and change one meaningful variable at a time before scaling.
11. Select tools by demonstrated utility, compatible licensing, platform, maintenance, and resource cost. Avoid an expensive migration solely because a different tool is popular.
12. Keep retrospectives focused on factual corrections and repeatable improvements, not exhaustive logs of private interactions.

## An isolated original verification trial
Two synthetic fixtures were implemented using Python's standard library, with no production systems or third-party workflow execution.

- Eight sequential checks passed: approval presence, expected revision, digest binding, duplicate retry, request identifier conflicts, staged interruption, subsequent version handling, and preservation of earlier records.
- Twelve SQLite transaction checks passed: approval presence and binding, operation-id binding, state/budget accounting, duplicate retry, immutable conflicts, same-operation concurrency, different-operation concurrency at the same revision, abrupt exit of a disposable process before commit and recovery, hard budget exhaustion, and stale revision rejection after process restart. The second suite took 1.175 seconds in the test environment.

These are bounded tests of original synthetic workflows, not a validation of Noodle itself or a production authorization mechanism. Real deployments need identity-backed authorization, concurrency and storage stress tests, handling of irreversible external actions, actual security boundaries, observability, and failure recovery. The tests support the usefulness of the approach, not a universal security claim.

## Decision
The reviewed release is interesting, but the strongest near-term benefit comes from extracting specific, independently verifiable practices rather than immediately replacing a functioning workflow with an orchestration framework. The source review did not execute Noodle, Pstack, or the 3D scenes; observed design and issue reports should not be represented as independently reproduced defects or performance results.

This note contains original conclusions and refers to public primary sources. It does not reproduce third-party assets or private project records.
