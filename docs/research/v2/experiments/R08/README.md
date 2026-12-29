# Reproduce the R08 controls trial

Run from the repository root with Python 3.14.10, standard library only, assertions enabled.

```sh
python3 docs/research/v2/experiments/R08/trial.py
```

The trial reads [case.json](case.json) and compares all six generated conversations with [transcripts.md](transcripts.md). It writes nothing. The complete synthetic inputs are in these files and [trial.py](trial.py). No model, provider, host, real user, network or deployment participates. Build IDs are immutable within the fixture. The trial clock is fixed at 2026-12-29 10:10 UTC.

## Results

Three deterministic runs produced identical output. The unit is one scripted conversation per option and persona. Each is also replayed with both detail overrides.

| Approach | Initial preference exchanges | Later preference exchanges | Changes to checks or next actions when only detail changed |
| --- | ---: | ---: | ---: |
| A · Presets | 2 | 0 | 0/2 |
| B · Independent settings | 1 | 0 | 0/2 |
| C · Contextual questions | 0 | 2 | 0/2 |

Each count excludes design decisions and action approvals. The architect explicitly approves the patch and repair. The developer delegates routine edits. Both retain release control. The fixed obligation list and scripted messages test the proposed separation by construction. They cannot establish whether a host follows it. Review failure, timings in the conversation and repair success are scenario inputs.

One matching grant passed. **28 variants were denied** across eight changed bindings, ten missing live facts, nine grant mutations and a confirmed route without a grant. Mutations include expiry at the exact boundary, past expiry, excess lifetime, future issue, malformed time, explicit revocation, denial, wrong issuer and changed ID. A separate hold blocks a previously valid grant. The positive case assumes the provider and authorized issuer have been verified independently. This small predicate relies on supplied facts. It cannot detect a forged source, enforce single consumption, resolve a race or measure real delivery.

## Reader trial still needed

Recruit 24 readers, half primarily architecture and half implementation. Give each one version of the same scenario to avoid revealing answers by repetition. Balance the three approaches and two scripts across both backgrounds. Hide approach names and the scoring key. Pause after design, review and release. Ask readers to explain ownership and the enforcement layer, why review failed, whether a repair is allowed now, who can ship, and what would prove success. Score one point each for user plus workspace with server enforcement, missing API denial, correct repair boundary, no release on hold even with dashboard access, and matching live build plus exposure, health and acceptance. Two independent scorers reconcile disagreements.

Report raw unauthorized-release answers first, then scores out of five, clarification count and median time per group. Pilot only. Redesign any view that leads readers to believe the hold permits release. Prefer A or C over B if a larger repeat shows better comprehension or lower effort without more authority mistakes. Reader comprehension, completion time, model consistency and actual cost are unmeasured.

## Inputs and handoff

Read-only comparison base and trial checkout at `4b838dbb950808ee22b2c1b581db691a8ab40ae3`. [#116](https://github.com/leandronoijo/r3nd/issues/116) and [#118](https://github.com/leandronoijo/r3nd/issues/118) supplied the execution boundaries. Local working-tree inputs below are identified by SHA-256. They are unnecessary to run the trial.

| Input | SHA-256 |
| --- | --- |
| docs/rend-v2-research-plan.md | 8c6b61983cb933c94e324f5f0859775d85c9987574db3232ce5524c733cae7f6 |
| R03 · typed records | 59e1961e93a99148b79a3f1a86298333a151a4c840aa4fcf30d9f6a35030d93b |
| R04 · offline display | dd8c028a2bab82626d423165861aa8fdba1a9c5dea924075946803a36fb29f82 |
| R05 · one developer | 7c369a2e5d884656807789a16982112cd1c43428577603f5ea722cac9e6a5fde |
| R06 · release facts and states | c033ff36d7bdcdd5be732b7e575376037df45558fdd9abdf1d7ca18f887dd866 |
| R07 · review and retry | d6af9a8adcf6894b8de6e67069c66c2d97bd55a31cc130f686f98839b6f1c819 |
| R11 · resume and evidence | 029131bbd2066a0f59fc9712a9651b89d5bdb026d7d7d8c547447c5fdd64f95b |

For #119, the seed asks for the choices and links a trusted decision to the run. The CLI validates record shape and links and renders a dated snapshot. The acting host or operator must recheck current policy, identity, provider state and access. Freeze the scope and receipt names with the shared example before consumers depend on them. The fixture's live flags simulate those answers and must never become user-editable authorization fields.

External documentation linked at point of use in [R08](../../R08-user-controls.md), accessed 2026-12-29. Page dates shown were VS Code 2026-12-15, PowerShell 7.6 2026-09-09, Android 2026-12-24 and Kubernetes 2026-08-18. Neither GitHub page showed an update date. These are design precedents, not evaluated tools.
