"""Rehearse the policy release from this hub alone. No network or deployment."""

import json
import subprocess
import sys
from pathlib import Path

from check import Violation, check
from publish import (
    ASSIGNMENT, CATALOG, MANIFEST, ORG, POLICY, ROOT, SKILL_FILE,
    artifacts, compare_copy, guidance, read_policy, verify,
)


BASELINE = "6a1bc17ac69cadd160bcdb6d090007e4d0d57fdf"
HERE = Path(__file__).resolve().parent


def baseline(path):
    command = ["git", "--no-pager", "show", f"{BASELINE}:{path.as_posix()}"]
    result = subprocess.run(command, cwd=ROOT, capture_output=True)
    if result.returncode:
        raise SystemExit("The Store-only release is missing. Use a full Git clone of the hub.")
    return result.stdout.decode("utf-8")


def verify_delivery(old, new):
    before, after = artifacts(old), artifacts(new)
    verify(after)
    if before[ASSIGNMENT] != after[ASSIGNMENT] or after[ASSIGNMENT] != baseline(ASSIGNMENT):
        raise SystemExit("The client assignment changed. This is not a policy-only update.")
    plugin = json.loads(after[MANIFEST])
    entry, = json.loads(after[CATALOG])["plugins"]
    if entry["version"] != new["version"] or plugin["version"] != new["version"]:
        raise SystemExit("The plugin and catalog versions disagree.")
    if not all(guidance(new) in after[path] for path in (ORG, SKILL_FILE)):
        raise SystemExit("The Skill and organization block do not share the same guidance.")

    saved = "Keep existing guidance.\n" + baseline(ORG) + "Keep other standards.\n"
    if compare_copy(saved, after[ORG]) != "Stale or edited KITE-07 block":
        raise SystemExit("The old admin block was not detected.")
    replaced = saved.replace(before[ORG], after[ORG])
    if compare_copy(replaced, after[ORG]) != "Matches":
        raise SystemExit("The replacement block does not match.")
    if compare_copy(replaced.replace("Maker:", "Edited:"), after[ORG]) == "Matches":
        raise SystemExit("An edited block passed with a copied digest.")


def result(old, filename, expected):
    path = HERE / "examples" / filename
    raw = path.read_bytes()
    if raw.decode("utf-8") != baseline(path.relative_to(ROOT)):
        raise SystemExit(f"{filename}: example changed since the baseline.")
    try:
        check(old, raw)
        previous = 0
    except Violation:
        previous = 1

    # Use the actual gate's process exit, not a simulated color or an AI answer.
    run = subprocess.run(
        [sys.executable, "-EsB", str(HERE / "check.py"), "--", str(path)],
        capture_output=True, text=True,
    )
    if (previous, run.returncode) != expected or run.stderr:
        raise SystemExit(f"{filename}: unexpected verdict ({previous}, {run.returncode}).")
    if filename == "exposed.json" and "API memberId is not masked" not in run.stdout:
        raise SystemExit("The exposed response failed for the wrong reason.")
    return ["PASS" if code == 0 else "FAIL" for code in (previous, run.returncode)]


def main():
    old = read_policy(baseline(POLICY.relative_to(ROOT)))
    new = read_policy(POLICY.read_text(encoding="utf-8"))
    verify_delivery(old, new)
    rows = [
        ("Store notice with full ID", *result(old, "store.txt", (1, 1))),
        ("Same masked screen, full API `memberId`", *result(old, "exposed.json", (0, 1))),
        ("Corrected response: `memberId` is `****0742`", *result(old, "corrected.json", (0, 0))),
    ]
    print("# KITE-07: the screen was masked, the API still sent the ID\n")
    print(f"| Identical fictional outputs | v{old['version']} (display) | v{new['version']} (all fields) |")
    print("|---|---|---|")
    for case, before, after in rows:
        print(f"| {case} | {before} | **{after}** |")
    print("""
**Why this rehearsal is green:** the real check rejected the exposed API field
(exit 1) and accepted the correction (exit 0). A required check would fail on
the exposed response.

## One source, three delivery paths, four uses

| Use | Verified here | Still needed outside this hub |
|---|---|---|
| VS Code Maker | New Skill and plugin version; assignment unchanged | Approve the marketplace once and confirm client refresh |
| GitHub.com cloud Maker | Generated organization text | Owner replaces the marked block once per affected organization |
| Copilot code review | Same organization block | No second paste. Target eligible PRs with an automatic review rule |
| Enforcement | Same checker, updated scope | Require the central workflow for compatible repositories |

**Admin copy rehearsal:** old block flagged, replacement matched, edited text
rejected. Live settings and client versions are unknown.

No application repository, editor, or organization was changed. No AI ran.
""".rstrip())


if __name__ == "__main__":
    main()
