"""Compare both live examples with the published Skill. No writes by default."""

import argparse
import os
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


OWNER = "ShawnMcGough"
HUB = "organization-skill-demo"
EXAMPLES = ("organization-skill-demo-store", "organization-skill-demo-support")
BRANCHES = ("main", "review")
SOURCE = "skills/kite-badge/SKILL.md"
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
    versions = {}
    for commit in text(hub, "rev-list", "--first-parent", "main", "--", SOURCE).splitlines():
        blob = text(hub, "rev-parse", f"{commit}:{SOURCE}")
        skill = git(hub, "cat-file", "blob", blob)
        version = re.findall(rb'^  version: "(\d+\.\d+\.\d+)"$', skill, re.M)
        if len(version) != 1 or b"\nname: kite-badge\n" not in skill:
            raise SystemExit(f"{commit[:7]}: check the Skill name and version.")
        label = version[0].decode()
        if label in versions.values():
            raise SystemExit(f"Version {label} was reused. Give each change a new version.")
        versions[blob] = label
        if len(versions) == 1:
            latest = (commit, blob, skill)
    if not versions:
        raise SystemExit("The published hub has no kite-badge Skill.")
    return versions, latest


def installed(repo, branch, versions):
    entry = text(repo, "ls-tree", "-r", branch, "--", COPY.rsplit("/", 1)[0])
    if not entry and len(versions) == 1 and not text(repo, "log", "-1", branch, "--", COPY):
        return "not installed"
    for blob, version in versions.items():
        if entry == f"100644 blob {blob}\t{COPY}":
            return version
    return "local change"


def publish(repo, latest, version):
    commit, blob, skill = latest
    if text(repo, "hash-object", "-w", "--stdin", data=skill) != blob:
        raise SystemExit(f"{repo.name}: the Skill copy did not match its source.")
    source = f"https://github.com/{OWNER}/{HUB}/blob/{commit}/{SOURCE}"
    updates = {}
    for branch in BRANCHES:
        # Edit just the Skill entry in a temporary Git index, never a user's checkout.
        git(repo, "read-tree", branch)
        git(repo, "update-index", "--add", "--cacheinfo", f"100644,{blob},{COPY}")
        tree = text(repo, "write-tree")
        if text(repo, "diff", "--name-only", branch, tree) != COPY:
            raise SystemExit(f"{repo.name}/{branch}: unexpected changes. Stopping.")
        parents = ["-p", branch]
        if branch == "review":
            parents.extend(["-p", updates["main"]])
        new = text(repo, "commit-tree", tree, *parents,
                   "-m", f"Sync kite-badge {version}", "-m", f"Source: {source}", "-m", TRAILER)
        updates[branch] = new
    refs = [f"{sha}:refs/heads/{branch}" for branch, sha in updates.items()]
    git(repo, "-c", "credential.helper=",
        "-c", "credential.https://github.com.helper=!gh auth git-credential",
        "push", "--atomic", "origin", *refs)
    print(f"{repo.name}: published {version} on both branches.")


def run(folder, write):
    versions, latest = releases(snapshot(folder, HUB))
    desired = versions[latest[1]]
    print(f"kite-badge {desired} | hub commit {latest[0][:7]}")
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
            pending.append(repo)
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
        for repo in pending:
            publish(repo, latest, desired)


if __name__ == "__main__":
    os.environ["GIT_TERMINAL_PROMPT"] = "0"
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--publish", action="store_true", help="Update Store and Support")
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        run(Path(temp), args.publish)
