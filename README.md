# Organization Skill Demo

**[Security-coding-standards](skills/security-coding-standards/SKILL.md)** | [Contoso Store](https://github.com/ShawnMcGough/organization-skill-demo-store) | [Contoso API](https://github.com/ShawnMcGough/organization-skill-demo-api)

**What the shopper sees:** `Contoso: Your order is ready at locker 12. Member: ****0742`

**What the phone receives:** The API can still send a second field with
the full member ID. All examples use the same fictional Contoso pickup.

## One security standard, two teams

Contoso's **KITE-07** starts with Store messages. Version 3 covers what
appears on screen. Look at the API proposal to see what that misses.

The owner edits just the Skill, bumps its version and pushes to this hub's
`main`. **`python sync.py --publish`** sends that version to both teams.
Run **`python sync.py`** to check all four branches without writing.

Our [script](sync.py) distributes the file. Copilot discovers project Skills
natively. Developers pull the branch, with no separate Skill install.

## Try it in two minutes

Pick either example. **Maker** drafts the requested change on `main`.
**Reviewer** inspects someone else's proposal on `review`.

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

Check tool activity for `security-coding-standards` and look for its version
and role in the reply. If needed, ask Copilot to read
`.github/skills/security-coding-standards/SKILL.md` on the selected branch.
This is an interactive review, not [GitHub PR code review](https://docs.github.com/en/copilot/concepts/code-review).
That requires a pull request and reads the change branch's Skill.

## Would this work for thousands of repositories?

**Not this script.** It clones two examples and pushes directly. Use
[organization instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-organization-instructions)
for shared text on GitHub.com, not to install a VS Code Skill. For exact
copies, protect versioned releases, target selected repositories in waves
and report which versions are installed or have local changes. Use separate
required checks to enforce rules. Skill guidance alone does not block a merge.

Run the demo from a hub clone with Python 3.9+, Git and network access.
Publishing also needs GitHub CLI signed in as the demo owner. Updates
are atomic per repository, not across both. The publisher stops on drift.

[GitHub project Skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) · [VS Code Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)
