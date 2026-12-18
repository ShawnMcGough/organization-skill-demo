---
name: security-coding-standards
description: Use when writing, changing or reviewing Contoso Store pickup messages or JSON API responses that identify a member, including the request in pickup.py.
metadata:
  version: "4.0.0"
  source: "https://github.com/ShawnMcGough/organization-skill-demo/blob/main/skills/security-coding-standards/SKILL.md"
---

# Security-coding-standards

## Contoso standard KITE-07: Protect member IDs

In Store messages and every field of an API response, show only the last
four digits of an eight-digit member ID. Replace the first four with
asterisks. Keep the ID as text so leading zeros survive. Fictional example:
`38190742` becomes `****0742`.

The phone receives the entire JSON response. A masked `display` does not
protect a full ID sent separately in `memberId` or another field.

## Maker

Read the request in `pickup.py`. Keep the existing wording and compute
the member label from the input, for example `f"****{member_id[-4:]}"`.
For an API, keep the whole message in `display` and reuse its masked ID
in `memberId`. Preserve the requested field names and unrelated data.
Show the proposed code and the result for the sample. Never hard-code digits.

## Reviewer

Inspect the outgoing message and every returned value, including nested
fields. Do not flag the fictional input fixture. For a violation,
cite KITE-07, the file, line and affected field. Explain the privacy impact
without repeating the full ID. Suggest the corrected line and show the
result. If compliant, say so.

For either role in this demo, reply in chat only. End with the Skill name,
its version from the metadata and the role, separate from the sample output.
