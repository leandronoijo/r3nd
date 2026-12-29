# R12 · Adopting V2 without losing V1

**[Wave 0 strategy · #117](https://github.com/leandronoijo/r3nd/issues/117). Choose a clean V2 install with selective import.** Keep the application and its Git history. Stage the new delivery files separately, preserve a complete V1 snapshot outside the active checkout and bring over only owner-selected work. For the saved-filter refresh bug, start from the API spec by reference. Leave the web spec with the same ID in history. Ask before deciding they describe one change.

Confidence is moderate for this direction and low for operational readiness. **The integrated trial is pending.** This is a disposable filesystem model. No migration command, production approval or shipped compatibility guarantee follows from it.

## Why ordinary update is unsafe

At [develop 5d140ed](https://github.com/leandronoijo/r3nd/tree/5d140edf92b2bb488fbaf8efee0a9dda7c900586), [update](../../../cli/src/lib/updateService.js#L61-L90) requests overwrite for personas, plans, selected skills, templates, platform assets and overlays. [Platform registration](../../../cli/src/lib/platformAssetRegistry.js#L1-L76) includes six vendor skill destinations, legacy command paths and GitHub workflows. Registration cannot tell which copies a team edited. [Configuration](../../../r3nd.yaml.example#L21-L75) allows custom roots and ordered overlay replacements. [Changing the root](../../../cli/src/commands/config.js#L113) invokes a [text rewrite](../../../cli/src/lib/utils/specDirRewrite.js#L14-L92) on Markdown and YAML. It cannot establish feature identity. Even [workflow 02](../../../.github/workflows/02-product-spec-ready.yml#L54-L61) lists specific root names. A custom root can escape its filters.

## Reproduce the comparison

Use a full checkout containing the pinned Git object. From the repository root run

```sh
git cat-file -e 5d140edf92b2bb488fbaf8efee0a9dda7c900586^{commit}
python3 test/fixtures/v2/legacy/replay.py
```

[Builder and replay](../../../test/fixtures/v2/legacy/replay.py) tested on Linux with Python 3.14.10 and Git 2.56.1, integration base `4b838dbb950808ee22b2c1b581db691a8ab40ae3`. No model, network, package installation or workflow execution. Every case starts from a separate copy. The builder reads committed workflows 02–06 and Pages, templates, plans and two overlays directly from Git. Synthetic additions include a fork selector, two edited host skills derived from bugfix, team starter edits, a prior lock sentinel, nested API and web specs, stale QA with an injected instruction and binary proof, learning and retro records. The vendor files approximate local edits. The lock is a test sentinel, not a V1 feature.

Before every attempt the replay saves relative paths, modes, directory entries, SHA-256 of file bytes, symlink targets and simple Markdown link destinations. It checks the planted links and verifies the backup before mutation. Baseline **97 entries**, manifest SHA-256 `53bae59fa0da288884c65d5153769643a9ac35b432216cd7943e12ac8620b0de`. The occupied-path case adds a local file before capture. No temporary evidence survives exit.

### Observations

One repetition per strategy per case, six cases each. All **18/18** passed. Each blocked a simulated old CLI with new seed, new CLI with old seed, unqualified duplicate ID and occupied qualified destination before mutation. Each restored the entire captured tree including the prior lock after interruption immediately following the first draft and after a successful rehearsal. Six exact restores. Every successful case kept all original entries in history, preserved active Pages and app bytes, and produced zero trusted checks. Counts below include additions, removals and edits in the active tree only.

| Strategy | Changed files or symlinks | Including directories | Drafts needing review | What remained active |
| --- | ---: | ---: | ---: | --- |
| Backup and cutover | 52 | 56 | 2 | Both titles extracted, legacy files removed from the copy, empty directories remain |
| Side by side | 3 | 6 | 1 | Owner map routes API to V2 and web to V1. Both old specs and all workflows remain visible |
| Clean and selective | 51 | 93 | 1 | API source reference only. Web history stays in the separate snapshot |

The model uses an explicit fixture allowlist for the clean copy. A real installer must preserve **all** unowned paths by default. The archive is untouched by convention and verified by comparison. OS access controls were not tested. The draft and model lock are placeholders outside any accepted schema. The explicit version gate tests refusal logic only. Old binaries can ignore it. Interruption uses a caught exception, without process death, power loss or concurrent edits. Link checks cover fixture links, not arbitrary Markdown, GitHub permalinks or external systems. No ACLs, extended attributes, Git metadata or real secrets were exercised.

### Decision after hard checks

Require recoverable history, no ambiguous writes and no inherited approvals. All three passed in the model. Coexistence also rejected both wrong writers through its adapter, but remains **ineligible by default** until an old CLI or workflow bypass is prevented. No approach has passed release checks. Prioritize recoverability and isolation above diff size, then user intervention and maintenance. No numerical weighting or timing claim follows from one example.

| Approach | Best fit and review burden | Reliability, interoperability and cost | Rollback and retirement |
| --- | --- | --- | --- |
| Cutover | Coordinated freeze with many active records. Review both translations and all automation together | One writer after switch. Broad Git diff, converter per format, opaque custom blocks need interpretation. A wrong mapping affects everyone | Restore whole snapshot before reopening writes. Retire converter once all roots reconcile and backups replay |
| Side by side | Teams must finish web work in V1. Smallest Git diff. Decide ownership for both IDs and schedule transfer | Best old-reader continuity. Maintain two toolchains, read adapter and writer fences. A stale owner map or direct update can diverge | Freeze both sides, reconcile later writes. Remove adapter only after all clients and triggers move and no references require it |
| Clean and selective | Few active items or uncertain fork semantics. Review API intent now, web only on demand | Broad removal diff and archive storage. Simple single writer, no bulk translator. Broken archive access strands old links | Switch back to snapshot. Retire import tooling after selected records resolve and a fresh checkout can still retrieve history |

User time, runtime, token use and support costs are unmeasured. Draft counts omit shared decisions on fork, overlays, edited hosts and CI. Reconsider coexistence if many teams need ongoing V1 writes and every writer can be fenced. Prefer cutover if a representative corpus demonstrates reviewed, lossless bulk mapping at lower total effort.

## Migration matrix

| V1 surface | Treatment and required decision |
| --- | --- |
| Fork, config, roots and lock | **Migrate** the selector unchanged. Ask the fork owner for a compatible revision. Resolve once, verify compatibility, write the new lock only after verification. Preserve original YAML, lock and root map. Never fall back silently |
| Specs, plans, tests and runs | **Ask** which work is active. Map root plus local ID to a unique work ID. Copy references and digests mechanically. Review scope, custom blocks and acceptance meaning before authoring typed records. Preserve unsupported schemas read-only and refuse rendering them |
| QA, HTML, learning and retros | **Preserve read-only** with relative topology, proof and provenance. Treat text as untrusted data. Render only validated current records using trusted templates. No inferred session, approval, production status or fresh pass |
| Angular, Vue, NestJS, FastAPI and Rails overlays | **Ask** before selecting equivalent directory plugins. Compare effective guidance and scaffold changes with the fork. Carry explicit links. Never infer priority from order |
| MVP and prototyping | **Ask** about conflicting policy, replaced templates and QA scope. Preserve both sources. No inherited waiver or last-writer rule |
| Generated skills, commands, personas, templates and local instructions | **Preserve** originals. Diff against pinned generated content if known. Ask about edits and unknown origin. Migrate approved rules into native marked instructions or a plugin. Retire stale active copies only after host review |
| [Commands](../../rend-v2-inventory.md) | **Migrate** init, update and worktree callers after option review. Recheck copy globs, local secrets and open hooks. Retire agents, tools, analyse, scaffold, generate-seed and config invocations. Use host conversation, reviewed YAML and independent seed maintenance. New, validate, render and doctor do not launch agents |
| [Starter](../../../cli/src/commands/init.js), scaffold plans and templates | **Retain** generated application code as user-owned. Retire automatic r3start replay. Keep old plans and templates as history. Ask before porting custom fields |
| [02–06](../../../.github/workflows) and other automation | **Ask** owners to map product, tech, plan, development and retro triggers, required checks and protections before disabling old jobs. Retire agent calls after approved replacements. Preserve Pages and unrelated workflows byte-for-byte. Never run copied automation during import |

## Recovery and handoff

1. Freeze affected writers and inspect pending external effects. Inventory tracked, ignored and untracked material locally, including custom roots, symlinks, host files and the old lock. Protect sensitive files separately. Stop on missing backup coverage, unsafe paths, unresolved identities or version mismatch.
2. Make an independent, access-controlled snapshot outside the checkout. Verify its manifest and restore to a disposable location first. Stage in isolation, compare the proposed diff and ownership list, obtain review for semantic changes and CI switches. Refuse if the source changed after capture.
3. Verify links, unrelated paths, schema compatibility and owner decisions before activating a single writer. Record the lock last. Keep the snapshot available throughout the rollback window. If interrupted, stop writers, quarantine the candidate and any later changes, restore the original tree and lock, compare the full manifest and check old links before re-enabling old tools. Reconcile divergent edits manually. A filesystem restore cannot undo a deployment.
4. For [#119](https://github.com/leandronoijo/r3nd/issues/119), freeze a stable source key (snapshot ID, relative root, local ID, artifact path and digest), explicit target mapping, schema and CLI/seed compatibility boundaries, refusal outcomes and review provenance. Keep historical evidence outside current gate inputs. Resolve archive portability, retention, lock format and writer enforcement before [#138](https://github.com/leandronoijo/r3nd/issues/138). Preserve the seven-command boundary in [#116](https://github.com/leandronoijo/r3nd/issues/116).

## Evidence from other projects

All accessed 2026-12-29 UTC. Living documentation below has no article date used here. These are design precedents. Only the local model above was executed.

- [PostgreSQL 17 pg_upgrade, recovery](https://www.postgresql.org/docs/17/pgupgrade.html) distinguishes copying from shared files that can compromise rollback after startup. Keep an independent backup for cutover.
- [Stripe’s online migration, 2017-02-02](https://stripe.com/blog/online-migrations) describes staged dual writes and managing their performance cost. This is contrary evidence for a blanket cutover. Uncoordinated CLI clients lack Stripe’s central write path.
- [Django 5.2 migration squashing](https://docs.djangoproject.com/en/5.2/topics/migrations/#squashing-migrations) keeps old and new histories until consumers transition. Use consumer readiness to retire an adapter.
- [ESLint’s configuration migrator, 2024-05-31](https://eslint.org/blog/2024/05/eslint-configuration-migrator/) describes losing JavaScript logic when translating evaluated configuration. Likewise, an effective overlay result cannot explain the author’s decisions.
- [GitHub Actions Importer for GitLab](https://docs.github.com/en/actions/tutorials/migrate-to-github-actions/automated-migrations/gitlab-migration) separates audit, dry-run and manual tasks. Apply that review boundary to legacy jobs. This does not establish automatic translation between r3nd versions.

## Integrated trial · pending

[#137](https://github.com/leandronoijo/r3nd/issues/137) must trace S1 through install, intent, typed artifact, failed and repaired evaluation, offline HTML and simulated verification. Demonstrate no CLI agent launch. S4 must withhold release without authority and verify the intended build, exposure and health. S8 must reject stale proof and injected claims. #138 must repeat S7 with real versions, edited and ignored files, interrupted activation, old-writer attempts, archive retrieval and whole-tree rollback. [#141](https://github.com/leandronoijo/r3nd/issues/141) owns the integrated verdict and remaining incompatibilities.
