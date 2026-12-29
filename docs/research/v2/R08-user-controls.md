# R08 · Who can act on saved filters?

**Recommend two independent choices.** “Keep updates short. You can edit and test this patch locally. Ask me before anything ships.” One developer can follow that instruction throughout the task. A request for implementation detail changes the explanation alone. Start with concise updates, ask before unrequested writes and retain release approval. Skip setup when the request already settles the choices.

[Issue #118](https://github.com/leandronoijo/r3nd/issues/118) · [Six paired conversations](experiments/R08/transcripts.md) · [Reproduction and human trial](experiments/R08/README.md) · [Example receipt](experiments/R08/case.json)

## What changes from V1

The [workflow modes](../../../README.md#L53-L155) vary the human handoffs. The [architect](../../../rnd/agents/architect.md#L12-L30) describes risks and boundaries and avoids writing code. The [team lead](../../../rnd/agents/team-lead.md#L9-L26) plans testable dependencies and avoids implementation too. [Quick feature](../../../rnd/skills/quick-feature/SKILL.md#L105-L119) calls for a specific yes/no plan approval before coding. These are written instructions. Inspection establishes neither enforcement nor a user's authority. Keep an applicable approval requirement when migrating. Import no standing grant from a role, old “yes”, workflow name or installed plugin.

## Which experience to offer

**Requirements first.** A, B and C pass the scripted checks for independent detail, unchanged tests, visible failed review and retained release control. All share the same action rules below. Reusing an agent's V1 role as authority fails the independence requirement and is excluded. The table compares the remaining tradeoffs qualitatively. Safety is mandatory, then favor fewer interruptions and simpler handoffs. Human reliability, actual latency and token use remain unknown.

| Choice and external precedent | When it helps | Cost, failure and migration |
| --- | --- | --- |
| A · Choose Architect or Developer, then set edits independently. [VS Code profiles](https://code.visualstudio.com/docs/configure/profiles) support shared settings and individual customization. | Teams already using common views can review a shared mapping in Git. Override the view per task. | Two initial preference turns here. Translate legacy labels to display settings only. Hosts must agree on mappings, and changes to a shared preset can surprise readers. Save resolved values so removing a preset is safe. |
| B · Choose detail and edits together, e.g. “detailed, delegate”. [PowerShell 7.6](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters?view=powershell-7.6) separates verbose output from optional confirmation controls. | One initial turn here. Explicit values transfer across hosts, are easy to diff and reset separately, and require the least mapping logic. | A combined question can get an ambiguous “yes”. Leave edits at ask and clarify only when needed. Migrate confirmed preferences field by field. PowerShell confirmation support varies by command. |
| C · Start with defaults. Offer detail at the design fork and delegation at the first edit. Save only confirmed choices. [Android guidance](https://developer.android.com/training/permissions/requesting) recommends asking in context. | No initial turn. Wins for read-only work that never reaches an edit. No legacy import needed. | Two later turns here. More prompt state to maintain and transfer. A missing answer on resume can repeat a question. Record the resolved choice and scope so the user can clear it. Mobile permission prompts say little about lengthy coding sessions. |

Local preferences stay private in all three. The same sanitized effective policy and decision references are reviewable in Git. C could beat B if people understand a concrete edit more readily than an upfront delegation choice. A can combine both questions too. Turn counts describe these scripts, not intrinsic performance. **Moderate confidence** in separating the axes, **low** in which presentation people understand best.

**Measured locally.** Six scripted conversations kept tests and permitted actions identical across detail overrides. One synthetic release grant passed and 28 variants failed, including expired and revoked grants. The [trial](experiments/R08/README.md) measures a proposed rule with supplied inputs. It cannot establish reader comprehension or live enforcement.

## What the developer remembers

| Scope | Proposed fields and behavior for [#119](https://github.com/leandronoijo/r3nd/issues/119) |
| --- | --- |
| Project | Read the team's Tests, Deployment and Verification from `r3nd/instructions/ci-cd.md` in conversation, outside `init`. Confirm missing facts. A dashboard procedure grants no access. Team restrictions remain binding. |
| Personal project defaults | In the host's private user settings keyed by stable project ID, store `schemaVersion: 1`, `detail: concise\|detailed`, `routineEdits: ask\|delegate`, `release: ask\|hold`, `confirmedAt` and `policyVersion` only on explicit “remember”. Delegation covers only requested tasks in scope. No private settings available means use defaults. |
| Task | Bind overrides to `workId`, actor, allowed paths, purpose and end of task. Record the effective authority version, restrictions and confirmation reference in the next run under `r3nd/work/<workId>/`. Git is history. A new host must confirm current authority against a trusted source before using it. |
| Current instruction | For display use current turn → task → personal project → concise. “Explain this query” expires after the answer. “Ask before any more edits” immediately suspends delegation. Announce the change, invalidate affected pending grants and refresh before resuming. Changing only detail leaves the authority version alone. |

A narrower restriction always wins. To widen scope, require an explicit authorized change naming the affected restriction, issue a new policy version and get fresh grants. A conflict, stale handoff or unverifiable instruction blocks only the dependent effect. Inspect any already-started action before retry or recovery. No preference can suppress a required test or reviewer.

## When to act

Immediately before each effect, require **current policy ∩ applicable approval ∩ provider gates for this step ∩ actual actor access**, plus fresh required checks and review. Unknown means stop. [GitHub protection rules](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) may allow one of several reviewers and make self-review prevention optional. [Approving a deployment](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments) can itself start delivery. Never assume a protected label enforces the team's stricter rule. [Kubernetes RBAC guidance](https://kubernetes.io/docs/concepts/security/rbac-good-practices/) also documents the indirect powers of apparently narrow permissions.

| Action | Default and evidence required |
| --- | --- |
| Edit and test locally | A direct request for a specific patch covers it. Otherwise ask or use confirmed delegation for reversible in-scope edits and isolated checks. New access rules, migrations, destructive tests and paid or external effects require separate decisions. |
| Merge or push that ships | Treat the trigger as release. Bind the exact ref, resulting candidate, audience and downstream targets before triggering. Unknown trigger or unpinned result blocks. A non-shipping push still needs write authority. |
| Deploy or expand exposure | One scoped approval per action and target. If submission only queues a gated request, authorize that separately. Wait for provider approval before execution. For manual delivery identify the operator and request proof. |
| Approve | Only an eligible independent human may satisfy the protected gate here. Show the exact effect before asking. No self-approval, inferred assent or admin bypass. A denial stops the attempt. |
| Retry | One authorized repair and one fresh independent recheck per failed handoff, then escalate. No automatic advancement before calibration. For delivery, inspect provider state by attempt ID first. Never repeat a pending or unknown effect. A confirmed new attempt needs fresh authority. |
| Roll back | Hold promotion. Seek separate permission naming current and recovery builds, target, data implications and operator. Verify recovery independently. The original request stays undelivered. |

**Receipt.** Link a trusted decision by ID from the run. Bind issuer, decision, executing actor, action, project/work/service and audience scope, immutable source and build, target, policy version, route revision, attempt ID, UTC issue and expiry times and revocation status. Include action-specific scope such as ref or recovery build. Proposed release limit is one use within 30 minutes or the shorter provider window. Expiry is exclusive. Require an authoritative lookup of the full decision and revocations at use, reserve the attempt once and reconcile interrupted effects. A Git copy cannot ensure authenticity or atomic consumption. Preserve superseded and revoked records as history. Expiry after a completed action does not erase proof of that action.

**Operator proof.** Accept a provider record, or a redacted capture if the team's evidence policy allows and a trusted reviewer can verify it. Require provider and deployment ID, operator and supplier identity references, timestamp, service, target, immutable live build mapped to source, status and exposure. Link the attempt and reviewer. Reject “done”, orphan screenshots and redactions hiding required fields. Keep credentials, unrelated identities and raw captures out of Git and HTML. Retain minimal approved references and disposition in run/check history under project policy. Keep captures in access-controlled storage through the verification and audit/rollback window, then purge per policy. If no window is defined, use provider references only and ask the owner before retaining captures. Record expiry or deletion. Missing required proof blocks a fresh claim.

**Delivery and display.** Keep the same work ID from refresh bug to planned workspace storage. Surface consequential choices, accepted decisions, holds, failures, repairs and release outcomes immediately. In chat and offline HTML always show work and candidate, decision and risk, current actor and allowed next action, approval scope and expiry or absence, failed or stale gates, evidence links, production state per target and blocker. Mark export time, policy version and unverified live status. HTML cannot authorize. Keep these facts expanded even on narrow screens. Use text labels and keyboard-accessible disclosure for supporting detail. Concise leads with UI → API → storage and ownership. Detailed adds interface, library, query pattern and test observations. Never hide a failed check behind disclosure.

A missing decision leaves delivery awaiting approval. With approvals in place, wait for the operator. A matching live build establishes deployment. Verify all targets only after migration, audience, health window and acceptance evidence agree. Missing proof blocks verification and a failed check stops promotion. Preserve known live facts in either case.

## Owner decisions

Confirm the acceptable approval lifetime, eligible approvers and source of live revocation/consumption records. Set the capture policy, reviewer and retention window per service. Until resolved, keep release manual and block unverifiable approvals. These choices are separate from the reader trial.
