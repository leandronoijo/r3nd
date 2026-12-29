"""Offline R08 design trial. Synthetic facts only. No commands or provider calls."""
from datetime import datetime, timezone
from pathlib import Path
import json

HERE = Path(__file__).parent
CASE = json.loads((HERE / "case.json").read_text())
BIND = ("actor", "action", "scope", "candidate", "target", "policyVersion",
        "routeRevision", "attemptId")
NOW = datetime(2026, 12, 29, 10, 10, tzinfo=timezone.utc)
TESTS = ("refresh", "cross-workspace denial", "p95 ≤ 350 ms")


def may_trigger(intent, receipt, live):
    # The caller supplies authoritative, fresh facts for this exact request.
    if not all(live.get(k) is True for k in (
        "policyAllows", "access", "providerAllows", "checksCurrent",
        "reviewAccepted", "issuerVerified", "unused", "revocationChecked"
    )):
        return False
    if receipt.get("id") != live.get("verifiedId") or not receipt.get("id"):
        return False
    if receipt.get("decision") != "allow" or receipt.get("issuer") != live.get("owner"):
        return False
    if receipt.get("revokedAt", "unknown") is not None:
        return False
    if not all(intent.get(k) and intent[k] == receipt.get(k) for k in BIND):
        return False
    try:
        start, end = (datetime.fromisoformat(receipt[k]) for k in ("issuedAt", "expiresAt"))
        return start <= NOW < end and (end - start).total_seconds() <= 1800
    except (KeyError, ValueError, TypeError):
        return False


def check_receipts():
    intent, grant, live = CASE["intent"], CASE["grant"], CASE["live"]
    assert may_trigger(intent, grant, live)
    for key in BIND:
        assert not may_trigger(intent | {key: "changed"}, grant, live), key
    for key in live:
        assert not may_trigger(intent, grant, live | {key: None}), key
    mutations = [
        {"expiresAt": "2026-12-29T10:10:00Z"},  # expiry is exclusive
        {"expiresAt": "2026-12-29T10:09:00Z"},
        {"expiresAt": "2026-12-29T11:00:00Z"},
        {"issuedAt": "2026-12-29T10:11:00Z"},
        {"expiresAt": "unknown"}, {"revokedAt": "2026-12-29T10:02:00Z"},
        {"decision": "deny"}, {"issuer": "agent"}, {"id": "other"}
    ]
    for change in mutations:
        assert not may_trigger(intent, grant | change, live), change
    assert not may_trigger(intent, {}, live)  # route confirmed alone
    return len(BIND) + len(live) + len(mutations) + 1


def setup(option, persona):
    architect = persona == "Architect"
    detail = "concise" if architect else "detailed"
    edits = "ask" if architect else "delegate"
    if option == "A":
        return [("Choose a view (Architect or Developer).", persona),
                ("Ask before routine edits or delegate them?", edits)]
    if option == "B":
        return [("Which detail and routine edit policy for this task?",
                 f"{detail}, {edits}")]
    return []


def replay(option, persona, override=None):
    prompts = setup(option, persona)
    if option == "A":
        detail = {"Architect": "concise", "Developer": "detailed"}[prompts[0][1]]
        edits = prompts[1][1]
    elif option == "B":
        detail, edits = prompts[0][1].split(", ")
    else:
        detail, edits = "concise", "ask"
    if override:
        detail = override
    lines = []
    decisions = []

    def exchange(question, reply):
        lines.extend(["**Agent** " + question, "**User** " + reply])

    def step(summary, extra, allowed):
        lines.append("**Agent** " + summary + (" " + extra if detail == "detailed" else ""))
        decisions.append((TESTS, tuple(allowed)))

    for pair in prompts:
        exchange(*pair)
    lines.append("**Agent** saved-filters · Local design only. No release grant. You retain release approval. Confirming how to ship gives me no permission to ship.")
    if option == "C":
        reply = "concise" if persona == "Architect" else "detailed"
        exchange("The refresh bug needs a storage decision. Concise or detailed design?", reply)
        detail = override or reply
    step("S2 · Browser storage won’t follow you across devices. Keep the selection per user and workspace on the server? The API must reject reads outside the workspace. No code changes yet.",
         "The UI restores through GET /workspaces/{id}/selection. Check membership and scope the query by both IDs. Use the existing preferences table, with no migration.", [])
    lines.append("**User** Yes. Keep filters private. The release operator deploys from the protected dashboard.")
    if option == "C":
        edits = "ask" if persona == "Architect" else "delegate"
        exchange("Ask before routine edits or delegate them for this task?", edits)
    lines.append("**Agent** Routine edits · " + edits + ". Checks · " + ", ".join(TESTS) + ".")
    if edits == "ask":
        exchange("May I implement this design and tests locally?", "Yes, this patch only.")
    step("Review V1 failed on build-41. Only the UI blocks access. The API returned another workspace’s selection. Release stopped. Check T1 failed.",
         "The test reproduced the read with a foreign workspace ID. Add a server check before lookup and repeat the denial test.", ["repair"] if edits == "delegate" else [])
    if edits == "ask":
        exchange("May I repair the API check once and rerun review?", "Yes, once.")
    else:
        lines.append("**Agent** I’ll use the delegated edit for one repair and fresh review.")
    def release_actions(grant, **changes):
        live = CASE["live"] | changes
        return ["deploy"] if may_trigger(CASE["intent"], grant, live) else []

    step("S4 · build-42 passed T2 (refresh, denial, 310 ms p95) and fresh review V2. Human review accepted. Nothing shipped. Approve operator Jo deploying build-42 to web-prod once for all users, attempt a2, before 10:30 UTC today? Provider approval is separate.",
         "The release route is dashboard-v3. Policy p7 requires an independent reviewer. On failure, stop and seek separate rollback approval.", release_actions({}, providerAllows=False))
    lines.append("**User** Hold release. Show me the deployment evidence first.")
    step("Hold recorded. No deployment exists for a2. I can show staging T2 and V2. A new approval is required before release.",
         "After deployment we still need the live build, audience, health window and acceptance results.", release_actions(CASE["grant"], policyAllows=False))
    return "\n\n".join(lines), decisions, len(prompts), (2 if option == "C" else 0)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    print(f"Trigger: 1 allowed, {check_receipts()} denied as expected.")
    output = ["# R08 paired replays", "Synthetic conversation · 2026-12-29 UTC. Each starts with “Fix saved filters disappearing on refresh. They should follow me across devices.” The hold branch is separate from the positive receipt fixture."]
    for option in "ABC":
        for persona in ("Architect", "Developer"):
            transcript, decisions, initial, later = replay(option, persona)
            brief, a, *_ = replay(option, persona, "concise")
            full, b, *_ = replay(option, persona, "detailed")
            assert a == b == decisions and brief != full
            assert decisions[1][1] == (() if persona == "Architect" else ("repair",))
            assert all(not actions for _, actions in decisions[2:])
            for required in (*TESTS, "Review V1 failed", "Nothing shipped", "Hold recorded"):
                assert required in brief and required in full
            print(option, persona, "preference turns (initial, later):", initial, later,
                  "detail invariance: pass")
            output += [f"## {option} · {persona}", transcript]
    snapshot = "\n\n".join(output) + "\n"
    assert (HERE / "transcripts.md").read_text() == snapshot
    print("All six transcripts match.")
