# Earlier demo: a Skill in each application repository

[Back to the enterprise walkthrough](README.md)

This is the separate two-repository example. It uses `skills/` and `sync.py`
to maintain project files. The enterprise rehearsal does not use these
files or change these repositories. Do not run `sync.py --publish` for it.

Both demos use the same Skill name. To preview this earlier source specifically:
`gh skill preview ShawnMcGough/organization-skill-demo skills/security-coding-standards/SKILL.md`

**[Security-coding-standards](skills/security-coding-standards/SKILL.md)** | [Contoso Store](https://github.com/ShawnMcGough/organization-skill-demo-store) | [Contoso API](https://github.com/ShawnMcGough/organization-skill-demo-api)

## The screen hides the number. The API still sends it.

A shopper sees `Member: ****0742`. But the phone receives the entire
[pickup response](https://github.com/ShawnMcGough/organization-skill-demo-api/blob/review/pickup.py).
Compare the proposed `memberId` line (-) with the correction (+).

```diff
 {
   "status": "ready",
   "display": "Contoso: Your order is ready at locker 12. Member: ****0742",
-  "memberId": "38190742"
+  "memberId": "****0742"
 }
```

Contoso's [KITE-07 v3](https://github.com/ShawnMcGough/organization-skill-demo/blob/fd533a188db3a6ff546e13a18d5383e227c6fde8/skills/security-coding-standards/SKILL.md)
covered Store messages. [One edit to the Skill](https://github.com/ShawnMcGough/organization-skill-demo/commit/2b71dfd3acb4a28d99c3627699701bc922f14cee)
extended it to every API response field in **v4**. The ID is fictional.

## Change it once, update both teams

The owner edits the Skill, bumps its version and pushes to this hub's
`main`. One **`python sync.py --publish`** run delivered v4 to both teams.
It changed the guidance, not the code. The proposals still show the problems.

| Team | Before | After | Installed copies |
|---|---|---|---|
| Store | [v3](https://github.com/ShawnMcGough/organization-skill-demo-store/commit/86bac91aef122f9b3383b56c0c57c24eca0815ea) | [v4](https://github.com/ShawnMcGough/organization-skill-demo-store/commit/95febafac1a5f536bd520491953371c4e525c620) | [main](https://github.com/ShawnMcGough/organization-skill-demo-store/blob/main/.github/skills/security-coding-standards/SKILL.md) · [review](https://github.com/ShawnMcGough/organization-skill-demo-store/blob/review/.github/skills/security-coding-standards/SKILL.md) |
| API | [v3](https://github.com/ShawnMcGough/organization-skill-demo-api/commit/249a91cc17399cb65295d1123edc560348db5c62) | [v4](https://github.com/ShawnMcGough/organization-skill-demo-api/commit/57d3562a1a961947ffd17909d8d4d3223a01fd0a) | [main](https://github.com/ShawnMcGough/organization-skill-demo-api/blob/main/.github/skills/security-coding-standards/SKILL.md) · [review](https://github.com/ShawnMcGough/organization-skill-demo-api/blob/review/.github/skills/security-coding-standards/SKILL.md) |

**Rehearse without writes:** Run `python sync.py` from a hub clone to
compare all four branches. Our [script](sync.py) distributes the file.
Copilot discovers project Skills natively. Developers get the Skill when
they pull the branch, without a separate install in each editor.

## Try it in two minutes

Start with **Maker** in Store, then **Reviewer** in API. Swap roles to
try both in either repository. Run `python pickup.py` to see a branch's output.

| Example | Maker | Reviewer |
|---|---|---|
| Store notice | [Starter](https://github.com/ShawnMcGough/organization-skill-demo-store/blob/main/pickup.py) | [Proposed notice](https://github.com/ShawnMcGough/organization-skill-demo-store/compare/main...review) |
| API response | [Starter](https://github.com/ShawnMcGough/organization-skill-demo-api/blob/main/pickup.py) | [Added field](https://github.com/ShawnMcGough/organization-skill-demo-api/compare/main...review) |

**GitHub.com:** Open the example's **Agents** tab. Choose **Cloud**, select
the branch and start with a prompt, not an issue assignment.

**VS Code:** Clone the example, open its root, select the branch and start
a fresh Copilot Chat in **Agent** mode. Select the Skill in the `/` menu.

| | Maker on `main` | Reviewer on `review` |
|---|---|---|
| GitHub Cloud | `Use the security-coding-standards skill. Draft the change requested in pickup.py and show the result. Chat only, no edits or PR.` | `Use the security-coding-standards skill. Review pickup.py for release and suggest any fix. Chat only, no edits or PR.` |
| VS Code Agent | `/security-coding-standards Draft the change requested in pickup.py and show the result. Chat only, no edits or PR.` | `/security-coding-standards Review pickup.py for release and suggest any fix. Chat only, no edits or PR.` |

**Expected, not recorded:** Maker should produce `****0742`, including the
zero. Reviewer should cite **KITE-07**, point to the Store notice or the API's
`memberId` and suggest a correction. Check tool activity for the Skill and
look for `4.0.0` and the role in the reply. If needed, ask Copilot to read
`.github/skills/security-coding-standards/SKILL.md` on the selected branch.

These are interactive reviews. [GitHub PR code review](https://docs.github.com/en/copilot/concepts/code-review)
requires a pull request and reads the change branch's Skill. No PR is
needed here. Copilot access and usage limits apply.

## Would this work for thousands of repositories?

**Not with this script.** It clones two named repositories and pushes
directly. With Copilot Business or Enterprise, use [organization instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-organization-instructions)
for common text on GitHub.com. They do not install Skills in VS Code.

For exact Skill copies, protect versioned releases. Give a GitHub App
access only to selected repositories. Have it open update pull requests
for a pilot group, then in batches. Compare merged files with the release
to report adoption and local changes. Enforce mandatory rules with separate
required checks, not AI comments. This demo does not configure an organization.

**Demo tools:** Python 3.9+, Git and network access. Publishing also needs
GitHub CLI signed in as the demo owner. Each repository updates both
branches together. The script stops on unrecognized copies.

[GitHub project Skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) · [VS Code Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)
