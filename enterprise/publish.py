"""Build and compare hub files only. No network access or settings changes."""

import argparse
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "enterprise/kite-07.json"
MARKETPLACE = "contoso-standards"
PLUGIN = "contoso-security"
SKILL = "security-coding-standards"
CATALOG = Path(".github/plugin/marketplace.json")
PACKAGE = Path("plugins") / PLUGIN
MANIFEST = PACKAGE / "plugin.json"
SKILL_FILE = PACKAGE / "skills" / SKILL / "SKILL.md"
ASSIGNMENT = Path("enterprise/managed-settings.example.json")
ORG = Path("enterprise/organization-instructions.txt")
BEGIN = "[BEGIN CONTOSO KITE-07]"
END = "[END CONTOSO KITE-07]"


def unique_fields(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON field.")
    return obj


def read_policy(text):
    rule = json.loads(text, object_pairs_hook=unique_fields)
    keys = {"rule", "version", "targets", "memberDigits", "showLast", "maker", "reviewer"}
    if not isinstance(rule, dict) or set(rule) != keys or rule["rule"] != "KITE-07":
        raise ValueError("Expected the supported KITE-07 policy fields.")
    if not isinstance(rule["version"], str) or not re.fullmatch(r"\d+\.\d+\.\d+", rule["version"]):
        raise ValueError("Specify a three-part release version.")
    if rule["targets"] not in (["store.display"], ["store.display", "api.*"]):
        raise ValueError("Unsupported coverage. Use store.display with optional api.*.")
    width, visible = rule["memberDigits"], rule["showLast"]
    if type(width) is not int or type(visible) is not int or not 1 <= visible < width <= 16:
        raise ValueError("Invalid number of visible member digits.")
    for role in ("maker", "reviewer"):
        if not isinstance(rule[role], str) or not rule[role].strip() or "\n" in rule[role]:
            raise ValueError(f"Provide one self-contained paragraph for {role}.")
    return rule


def guidance(rule):
    width, visible = rule["memberDigits"], rule["showLast"]
    covered = "the Store pickup message shown to a shopper"
    if "api.*" in rule["targets"]:
        covered += " and every API response field, including nested values"
    return (
        f"Contoso {rule['rule']} v{rule['version']}: Protect member IDs.\n"
        f"Apply this rule to {covered}.\n"
        f"Member IDs have {width} digits. Replace the first {width - visible} digits "
        f"with asterisks. Show only the last {visible} digits. Never include the full "
        "ID alongside a masked copy.\n\n"
        f"Maker: {rule['maker']}\n\nReviewer: {rule['reviewer']}"
    )


def artifacts(rule):
    body = guidance(rule)
    digest = hashlib.sha256(body.encode()).hexdigest()
    outputs = "pickup messages" + (" and API responses" if "api.*" in rule["targets"] else "")
    description = f"Apply Contoso member privacy when drafting or reviewing {outputs}."
    plugin = {"name": PLUGIN, "version": rule["version"], "description": description}
    catalog = {
        "name": MARKETPLACE,
        "owner": {"name": "Contoso demo"},
        "plugins": [{**plugin, "source": "./" + PACKAGE.as_posix()}],
    }
    manifest = {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", **plugin}
    assignment = {
        "extraKnownMarketplaces": {
            MARKETPLACE: {
                "source": {"source": "github", "repo": "ShawnMcGough/organization-skill-demo"},
                "autoUpdate": True,
            }
        },
        "enabledPlugins": {f"{PLUGIN}@{MARKETPLACE}": True},
    }
    skill = (
        f"---\nname: {SKILL}\ndescription: {description}\nmetadata:\n"
        f'  version: "{rule["version"]}"\n  guidance-sha256: "{digest}"\n---\n\n'
        f"# Security-coding-standards\n\n{body}\n"
    )
    return {
        CATALOG: json.dumps(catalog, indent=2) + "\n",
        MANIFEST: json.dumps(manifest, indent=2) + "\n",
        ASSIGNMENT: json.dumps(assignment, indent=2) + "\n",
        SKILL_FILE: skill,
        ORG: f"{BEGIN}\n{body}\n\nGuidance SHA-256: {digest}\n{END}\n",
    }


def verify(files):
    stale = []
    for path, expected in files.items():
        output = ROOT / path
        if output.resolve() != output or not output.is_file() or output.read_bytes() != expected.encode():
            stale.append(str(path))
    if stale:
        raise ValueError("Missing or stale release files: " + ", ".join(stale))
    for path in (ROOT / PACKAGE).rglob("*"):
        if path.is_symlink() or (path.is_file() and path.relative_to(ROOT) not in files):
            raise ValueError(f"Unexpected plugin content: {path.name}")


def compare_copy(saved, expected):
    lines = saved.splitlines()
    if lines.count(BEGIN) != 1 or lines.count(END) != 1:
        return "Missing or ambiguous KITE-07 block"
    if lines[lines.index(BEGIN):lines.index(END) + 1] != expected.splitlines():
        return "Stale or edited KITE-07 block"
    return "Matches"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--build", action="store_true", help="Regenerate only the five hub outputs")
    mode.add_argument("--compare", type=Path, metavar="FILE", help="Compare a local copy of admin text")
    args = parser.parse_args()
    rule = read_policy(POLICY.read_text(encoding="utf-8"))
    files = artifacts(rule)
    if args.build:
        for path, content in files.items():
            target = ROOT / path
            if target.resolve() != target:
                raise ValueError(f"Refusing a redirected output: {path}")
            if not target.exists() or target.read_bytes() != content.encode():
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content.encode())
                print(f"Built {path}")
    verify(files)
    print(f"KITE-07 v{rule['version']}: hub files match. Live settings not read.")
    if args.compare:
        result = compare_copy(args.compare.read_text(encoding="utf-8-sig"), files[ORG])
        print(f"Supplied text only: {result}.")
        return int(result != "Matches")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
