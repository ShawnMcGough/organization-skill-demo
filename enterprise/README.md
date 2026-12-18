# Operating the enterprise demo

[Presenter walkthrough](../README.md) | [Policy](kite-07.json) | [Manual rehearsal](../.github/workflows/enterprise-rehearsal.yml)

Run these commands from `enterprise` in a full Git clone with Python 3.9+
and Git. No sign-in, editor install or application checkout is needed.

```text
python -B demo.py
```

This rebuilds the expected outputs in memory, compares them with the files
in the hub and replays the [Store-only release](https://github.com/ShawnMcGough/organization-skill-demo/blob/6a1bc17ac69cadd160bcdb6d090007e4d0d57fdf/enterprise/kite-07.json)
against today's rule. It also checks an old, edited and replacement admin
block. It cannot tell whether an organization or a laptop is current.

## When the standard changes

Edit **only** [kite-07.json](kite-07.json), including the version. Run
`python -B publish.py --build` and review the diff. Commit the source and
generated files together in the hub. `python -B publish.py` reports missing
or changed outputs without writing. The checker reads the structured rule
directly. It does not interpret Markdown or call a model.

The two supported scopes are `store.display` alone and `store.display` plus
`api.*`. The rehearsal specifically tests that expansion. A different type
of rule needs a corresponding checker and examples.

## Delivery paths

**1. VS Code Maker.** The [marketplace](../.github/plugin/marketplace.json)
points to the [plugin manifest](../plugins/contoso-security/plugin.json)
and its [Skill](../plugins/contoso-security/skills/security-coding-standards/SKILL.md).
The [assignment example](managed-settings.example.json) is not active.
In a real enterprise use an approved, protected marketplace. Merge its
entry and plugin ID into `copilot/managed-settings.json` in the designated
`.github-private` governance repository. Preserve existing settings and
allowlists. The example names this public demo for inspection, not production.

`enabledPlugins` requires the plugin. `autoUpdate: true` lets supported
clients refresh installed plugins from an allowed marketplace without an
assignment edit. It is not proof of delivery or Skill invocation. Check
the installed version and Skill in **Chat: Open Customizations** on a pilot
client. [Managed plugins](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/manage-plugin-marketplaces-and-plugins) |
[Automatic updates](https://github.blog/changelog/2026-08-26-enterprise-managed-settings-now-support-autoupdate-for-plugin-marketplaces/)

**2. GitHub.com cloud Maker and Copilot code review.** Both use
[one self-contained block](organization-instructions.txt). For each
affected Copilot Business or Enterprise organization, an owner opens
**Organization Settings > Copilot > Custom instructions > Preferences and instructions**.
Append the whole block the first time. Later, replace only `[BEGIN CONTOSO KITE-07]`
through `[END CONTOSO KITE-07]`, including both markers. Preserve other text
and **Save changes** once. There is no second Reviewer field to maintain.

We found no documented API for writing this instructions body. The
[code review settings API](https://docs.github.com/en/rest/copilot/copilot-code-review)
is not a text publisher. Do not paste a URL in place of the guidance.
To check a saved copy, keep its UTF-8 text **outside the repository** and run
`python -B publish.py --compare PATH_TO_FILE`. It compares the block's
actual text and digest, not just the version. Nonzero means missing,
ambiguous, stale or edited. It never uploads or modifies the supplied text.
[Organization instructions](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions#about-organization-custom-instructions)

**3. Enforcement.** In a trusted GitHub Enterprise Cloud source repository,
keep this `enterprise` directory and place [the workflow example](required-workflow.yml)
under `.github/workflows/`. Protect the source. On selected default branches,
configure **Require workflows to pass before merging** to follow its protected
release branch. Separately enable **Automatically request Copilot code review**
and **Review new pushes** for eligible PRs. Neither setting contains the rule.
This personal hub does not activate either control.

### What the gate can actually check

```text
python -B check.py examples/exposed.json
python -B check.py examples/corrected.json
```

The first command must fail. The second must pass. Exit 2 means invalid
input or an unreadable rule. Unlike `demo.py`, the workflow passes the
checker exit code through unchanged.

The example targets a narrow existing contract: root `pickup.py` is a
standalone Python 3.12 standard-library program printing one UTF-8 Store
notice starting with `Contoso: ` or one JSON object with that notice in
`display` (64 KiB maximum). `Member: ` introduces the final label. A
`memberId` field must have the configured mask and agree with that label.
The full-response check also treats any run of eight ASCII digits as a
possible ID, including nested data. Other long numbers can be flagged;
split or encoded identifiers and unexercised code paths are not covered.
This checks one sample, not production traffic. Other services need a
trusted output adapter and representative test cases.

The workflow reads only `pickup.py` at the proposed merge revision. It runs
that program as a non-root user in a restricted, networkless container
without credentials or host mounts. The [central action](action.yml) reads
the resulting data. Its [`$/enterprise` reference](https://github.blog/changelog/2026-07-30-reference-same-repository-actions-with-self-repository-syntax/)
selects the workflow's own revision, not a policy supplied by the app.
[Ruleset workflow requirements](https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets#require-workflows-to-pass-before-merging)
