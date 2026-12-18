# Organization Skill Demo

**One Contoso security rule. Three delivery paths. Four uses.**

A shopper sees `Member: ****0742` on the pickup screen. Their phone also
receives `"memberId": "38190742"`. Contoso extended **KITE-07** from the
visible message to every field the API sends. The member ID is fictional.

## Show the change

1. Open [the policy change](https://github.com/ShawnMcGough/organization-skill-demo/commit/79cbfdedc4cfeba617c4e83892e2fb9f3808d9d5). The author edited only [kite-07.json](enterprise/kite-07.json). The generator updated the other four files.
2. Open the [completed rehearsal](https://github.com/ShawnMcGough/organization-skill-demo/actions/runs/50370906939). Compare the **same outputs** under both releases. Neither application repository changed.
3. To repeat without deploying anything, run `python -B demo.py` from the `enterprise` folder of a full clone, or use [Run workflow](https://github.com/ShawnMcGough/organization-skill-demo/actions/workflows/enterprise-rehearsal.yml).

| What the app sends | v3: screen only | v4: all fields |
|---|---|---|
| [Store notice with the full ID](enterprise/examples/store.txt) | Fail | Fail |
| [Masked screen, full API field](enterprise/examples/exposed.json) | Pass | **Fail** |
| [Masked screen and `"memberId": "****0742"`](enterprise/examples/corrected.json) | Pass | Pass |

**A green rehearsal means the check caught the bad example.** The actual
checker exits 1 for the exposed response and 0 for the correction.

## Who gets the change?

| Use | Delivery | What an administrator does |
|---|---|---|
| VS Code Maker | [Marketplace](.github/plugin/marketplace.json) and [packaged Skill](plugins/contoso-security/skills/security-coding-standards/SKILL.md) | [Assign once](enterprise/managed-settings.example.json). Supported clients can refresh automatically. |
| GitHub.com cloud Maker | [Organization instructions](enterprise/organization-instructions.txt) | Replace the marked block and save once per affected organization when guidance changes. |
| GitHub.com Copilot code review | **The same organization block** | No second paste. Set automatic review and review of new pushes once. |
| Enforcement | [Required workflow example](enterprise/required-workflow.yml) and [checker](enterprise/check.py) | Target compatible repositories once with a ruleset. The check, not an AI comment, can block merging. |

This hub builds the files and runs a model-free rehearsal. It does **not**
install the plugin, update organization settings, run Copilot or enforce
rules on live repositories. [Admin setup, drift checks and limitations](enterprise/README.md)

## Try it in two minutes

Looking for the **earlier project Skill** approach? Use the
[Store and API prompts](repository-copy-demo.md#try-it-in-two-minutes).
That separate demo distributes files into two application repositories.
