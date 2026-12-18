# Organization Skill Demo

**[One Skill: kite-badge](skills/kite-badge/SKILL.md)** · [Store](https://github.com/ShawnMcGough/organization-skill-demo-store) · [Support](https://github.com/ShawnMcGough/organization-skill-demo-support)

Kitefield Club writes one playbook. **Maker** drafts a member message.
**Reviewer** checks someone else's draft. Try both jobs in either repository,
in the cloud or in VS Code. All IDs are fictional club memberships.

## Set it once

The owner edits only the Skill above, bumps its version and publishes it on
this hub's `main`. From the hub folder, run **`python sync.py --publish`**
once for both repositories. Anyone can run **`python sync.py`** to check
the four live branches without changing them.

Copilot discovers a project Skill in each checkout. Our [small publisher](sync.py)
puts the same file on `main` and `review`. It is not a global setting.
There is no separate Skill install per developer. Pull the branch to get updates.

## Try it in two minutes

Pick a row. Open a fresh session for each role. Use **`main` for Maker**
and **`review` for Reviewer**.

| Example | Starter | Proposed change | Expected badge |
|---|---|---|---|
| Store pickup | [main](https://github.com/ShawnMcGough/organization-skill-demo-store/blob/main/message.py) | [review](https://github.com/ShawnMcGough/organization-skill-demo-store/blob/review/message.py) | `KF-****-0742` |
| Support reply | [main](https://github.com/ShawnMcGough/organization-skill-demo-support/blob/main/message.py) | [review](https://github.com/ShawnMcGough/organization-skill-demo-support/blob/review/message.py) | `KF-****-5183` |

**GitHub.com:** Open the example's **Agents** tab. Start a prompt, choose
**Cloud** and the branch. Do not assign an issue or select Create pull request.
**VS Code:** Clone the example, open its root, select the branch and start
Copilot Chat in **Agent** mode. Pick `/kite-badge` in the slash menu.

| | Maker on `main` | Reviewer on `review` |
|---|---|---|
| GitHub.com Cloud | `Use the kite-badge skill. Draft a change to message.py that adds the member ID. Show the result in chat only. No edits or PR.` | `Use the kite-badge skill. Review message.py for release. Show any issue and a corrected line in chat only. No edits or PR.` |
| VS Code Agent | `/kite-badge Draft a change to message.py that adds the member ID. Show the result in chat only. No edits or PR.` | `/kite-badge Review message.py for release. Show any issue and a corrected line in chat only. No edits or PR.` |

**Look for:** Maker's sample should show the badge above. Reviewer should
flag the full ID on line 2 as **KITE-07** and suggest a line that produces
the same badge. These are expected results, not recorded AI responses.

**Confirm the Skill loaded:** Check the activity for `kite-badge` and the
version and role at the end of the answer. If the activity is unclear,
ask: `Read .github/skills/kite-badge/SKILL.md in this branch and apply it.`
Reading the file explicitly is a fallback, not proof of automatic selection.

This is an interactive review, not [GitHub pull request review](https://docs.github.com/en/copilot/concepts/code-review).
The latter needs a pull request and reads the change branch's Skill.
Neither walkthrough needs a PR. Copilot access and usage limits apply.

## Administrator notes

Use Python 3.9+ and Git with network access. Publishing also needs GitHub
CLI signed in as the demo owner. The command checks both repositories
before writing, refuses unrecognized copies, and updates the two branches
together per repository without force. If interrupted between repositories,
check status and rerun. Each sync commit links to its exact source.

[GitHub project Skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) · [VS Code Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)
