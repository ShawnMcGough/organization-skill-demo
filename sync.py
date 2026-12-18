"""Compare both live examples with the published Skill. No writes by default."""

import argparse
import os
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


OWNER = "ShawnMcGough"
HUB = "organization-skill-demo"
EXAMPLES = ("organization-skill-demo-store", "organization-skill-demo-api")
BRANCHES = ("main", "review")
SKILL = "security-coding-standards"
SOURCE = f"skills/{SKILL}/SKILL.md"
COPY = ".github/" + SOURCE
AUTHOR = "64036+ShawnMcGough@users.noreply.github.com"
TRAILER = "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"


def git(repo, *args, data=None):
    return subprocess.check_output(
        ["git", "--no-pager", "--git-dir", str(repo), *args], input=data
    )


def text(repo, *args, data=None):
    return git(repo, *args, data=data).decode().strip()


def snapshot(folder, name):
    url = f"https://github.com/{OWNER}/{name}.git"
    repo = folder / name
    subprocess.run(
        ["git", "--no-pager", "-c", "credential.helper=", "clone",
         "--quiet", "--bare", "--no-tags", "--template=", url, str(repo)],
        check=True,
    )
    if text(repo, "remote", "get-url", "--push", "origin") != url:
        raise SystemExit(f"{name}: unexpected remote. Stopping.")
    return repo


def releases(hub):
    # A rename is safe only if the old path and contents match a real hub release.
    versions = {}
    commits = text(hub, "rev-list", "--first-parent", "main", "--", "skills").splitlines()
    if not commits:
        raise SystemExit("The published hub has no Skill.")
    for commit in commits:
        entry = text(hub, "ls-tree", "-r", commit, "--", "skills")
        match = re.fullmatch(r"100644 blob ([a-f0-9]+)\t(skills/([a-z0-9-]+)/SKILL\.md)", entry)
        if not match:
            raise SystemExit(f"{commit[:7]}: expected exactly one Skill file.")
        blob, path, name = match.groups()
        skill = git(hub, "cat-file", "blob", blob)
        version = re.findall(rb'^  version: "(\d+\.\d+\.\d+)"$', skill, re.M)
        if len(version) != 1 or f"\nname: {name}\n".encode() not in skill:
            raise SystemExit(f"{commit[:7]}: check the Skill name and version.")
        label = version[0].decode()
        if label in versions:
            raise SystemExit(f"Version {label} was reused. Give each change a new version.")
        versions[label] = (".github/" + path, blob)
        if commit == commits[0]:
            if path != SOURCE:
                raise SystemExit(f"Expected {SOURCE} in the published hub.")
            latest = (commit, blob, skill, label)
    return versions, latest


def installed(repo, branch, versions):
    entry = text(repo, "ls-tree", "-r", branch, "--", ".github/skills")
    for version, (path, blob) in versions.items():
        if entry == f"100644 blob {blob}\t{path}":
            return version
    return "local change"


def publish(repo, latest, previous):
    commit, blob, skill, version = latest
    if text(repo, "hash-object", "-w", "--stdin", data=skill) != blob:
        raise SystemExit(f"{repo.name}: the Skill copy did not match its source.")
    source = f"https://github.com/{OWNER}/{HUB}/blob/{commit}/{SOURCE}"
    entries = f"100644 {blob}\t{COPY}\n"
    if previous != COPY:
        # Mode 0 removes only the verified previous path from the temporary index.
        entries = f"0 {'0' * len(blob)}\t{previous}\n" + entries
    updates = {}
    for branch in BRANCHES:
        # Edit just the Skill entry in a temporary Git index, never a user's checkout.
        git(repo, "read-tree", branch)
        git(repo, "update-index", "--index-info", data=entries.encode())
        tree = text(repo, "write-tree")
        changed = text(repo, "diff", "--no-renames", "--name-only", branch, tree)
        if set(changed.splitlines()) != {previous, COPY}:
            raise SystemExit(f"{repo.name}/{branch}: unexpected changes. Stopping.")
        parents = ["-p", branch]
        if branch == "review":
            parents.extend(["-p", updates["main"]])
        new = text(repo, "commit-tree", tree, *parents,
                   "-m", f"Sync {SKILL} {version}", "-m", f"Source: {source}", "-m", TRAILER)
        updates[branch] = new
    refs = [f"{sha}:refs/heads/{branch}" for branch, sha in updates.items()]
    git(repo, "-c", "credential.helper=",
        "-c", "credential.https://github.com.helper=!gh auth git-credential",
        "push", "--atomic", "origin", *refs)
    print(f"{repo.name}: published {version} on both branches.")


def run(folder, write):
    versions, latest = releases(snapshot(folder, HUB))
    desired = latest[3]
    print(f"{SKILL} {desired} | hub commit {latest[0][:7]}")
    pending = []
    conflicts = []
    for name in EXAMPLES:
        repo = snapshot(folder, name)
        main, review = (installed(repo, b, versions) for b in BRANCHES)
        if main != review or main == "local change":
            conflicts.append(name)
            status = "needs review"
        elif main == desired:
            status = "current"
        else:
            if text(repo, "merge-base", "main", "review") != text(repo, "rev-parse", "main"):
                raise SystemExit(f"{name}: bring review up to date with main before publishing.")
            pending.append((repo, versions[main][0]))
            status = "update available"
        print(f"{name}: main {main}, review {review} | {status}")
    if conflicts:
        raise SystemExit("No updates. Resolve drift in " + ", ".join(conflicts))
    if not pending:
        print("Both examples are current. No changes.")
    elif not write:
        raise SystemExit("Read-only check. No changes.")
    else:
        user = subprocess.check_output(["gh", "api", "--hostname", "github.com", "user", "--jq", ".login"])
        if user.decode().strip() != OWNER:
            raise SystemExit("Only the demo owner can publish.")
        for role in ("AUTHOR", "COMMITTER"):
            os.environ[f"GIT_{role}_NAME"] = OWNER
            os.environ[f"GIT_{role}_EMAIL"] = AUTHOR
        for repo, previous in pending:
            publish(repo, latest, previous)


if __name__ == "__main__":
    os.environ["GIT_TERMINAL_PROMPT"] = "0"
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--publish", action="store_true", help="Update Store and API")
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        run(Path(temp), args.publish)
