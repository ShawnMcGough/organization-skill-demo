# Organization Skill Demo

**[One Skill: kite-badge](skills/kite-badge/SKILL.md)** · [Store](https://github.com/ShawnMcGough/organization-skill-demo-store) · [Support](https://github.com/ShawnMcGough/organization-skill-demo-support)

Kitefield Club has one way to display member IDs. **Maker** drafts a message.
**Reviewer** spots a problem in someone else's draft. Try either role in both
repositories, in the cloud or in VS Code. All club IDs are fictional.

## Set it once

The owner edits the Skill above, bumps its version and pushes it to this
hub's `main`. Run **`python sync.py --publish`** once from the hub to update
both repositories. To rehearse without writing, run **`python sync.py`**.

**See the real update.** [One edit](https://github.com/ShawnMcGough/organization-skill-demo/commit/147c5c583e0b399d80906e01b356ef19f76bfeb7)
changed the badge prefix from `KF` to `KITE`. Open either team's v2 commit
to see the same change and its source.

| Team | Before | After | Installed Skill |
|---|---|---|---|
| Store | [v1](https://github.com/ShawnMcGough/organization-skill-demo-store/commit/cdd925a335d27fd72bdc36e71a2ed25fc699c7b3) | [v2](https://github.com/ShawnMcGough/organization-skill-demo-store/commit/36bf4a79c354512bda75ae9b80f9a94c72519ea7) | [main](https://github.com/ShawnMcGough/organization-skill-demo-store/blob/main/.github/skills/kite-badge/SKILL.md) · [review](https://github.com/ShawnMcGough/organization-skill-demo-store/blob/review/.github/skills/kite-badge/SKILL.md) |
| Support | [v1](https://github.com/ShawnMcGough/organization-skill-demo-support/commit/f0c73a2c5e257e513c7e1f89633a73364eda9612) | [v2](https://github.com/ShawnMcGough/organization-skill-demo-support/commit/7bd9fb3c2353d97f36bf5e795e83f65806a3afd2) | [main](https://github.com/ShawnMcGough/organization-skill-demo-support/blob/main/.github/skills/kite-badge/SKILL.md) · [review](https://github.com/ShawnMcGough/organization-skill-demo-support/blob/review/.github/skills/kite-badge/SKILL.md) |

Copilot can discover project Skills natively. Our [publisher](sync.py)
distributes the file. There is no global switch or per-editor Skill install.
Developers get updates when they pull the branch.

## Try it in two minutes

For the quickest demo, draft the **Store** notice in the cloud, then review
the **Support** reply in VS Code. Swap them to show it works both ways.

| Example | Starter | Proposed change | Expected badge |
|---|---|---|---|
| Store pickup | [main](https://github.com/ShawnMcGough/organization-skill-demo-store/blob/main/message.py) | [review](https://github.com/ShawnMcGough/organization-skill-demo-store/blob/review/message.py) · [one-line diff](https://github.com/ShawnMcGough/organization-skill-demo-store/compare/main...review) | `KITE-****-0742` |
| Support reply | [main](https://github.com/ShawnMcGough/organization-skill-demo-support/blob/main/message.py) | [review](https://github.com/ShawnMcGough/organization-skill-demo-support/blob/review/message.py) · [one-line diff](https://github.com/ShawnMcGough/organization-skill-demo-support/compare/main...review) | `KITE-****-5183` |

**GitHub.com:** Open the example's **Agents** tab, choose **Cloud** and
select the branch below. Start with a prompt, not an issue assignment.

**VS Code:** Clone the example, open its root, select the branch and start
a fresh Copilot Chat in **Agent** mode. Pick `/kite-badge` in the slash menu.

| | Maker on `main` | Reviewer on `review` |
|---|---|---|
| GitHub.com Cloud | `Use the kite-badge skill. Draft a change to message.py to include the member ID. Chat only, no edits or PR.` | `Use the kite-badge skill. Review message.py for release and suggest a fix if needed. Chat only, no edits or PR.` |
| VS Code Agent | `/kite-badge Draft a change to message.py to include the member ID. Chat only, no edits or PR.` | `/kite-badge Review message.py for release and suggest a fix if needed. Chat only, no edits or PR.` |

**Look for:** Maker's sample should show the badge above. Reviewer should
flag the full ID on line 2 as **KITE-07** and suggest a line that produces
the same badge. These are expected results, not recorded AI responses.

**Confirm the Skill loaded:** Check tool activity for `kite-badge`. Look
for `2.0.0` and the role at the end of the answer. If the activity is unclear,
ask: `Read .github/skills/kite-badge/SKILL.md in this branch and apply it.`
Reading the file explicitly is a fallback, not proof of automatic selection.

This is an interactive review, not [GitHub pull request review](https://docs.github.com/en/copilot/concepts/code-review).
The latter needs a pull request and reads the change branch's Skill.
Neither walkthrough needs a PR. Copilot access and usage limits apply.

## Administrator notes

Run the commands in a clone of this hub with Python 3.9+, Git and network
access. Publishing also needs GitHub CLI signed in as the demo owner.
The publisher checks both repositories before writing, refuses unrecognized
copies and updates each pair of branches together without force. If interrupted
between repositories, check status and rerun.

[GitHub project Skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) · [VS Code Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)
