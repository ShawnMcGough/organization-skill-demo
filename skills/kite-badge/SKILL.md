---
name: kite-badge
description: Use when drafting, editing or reviewing a customer message that identifies a Kitefield Club member, including store pickup notices and support replies in message.py.
metadata:
  version: "2.0.0"
  source: "https://github.com/ShawnMcGough/organization-skill-demo/blob/main/skills/kite-badge/SKILL.md"
---

# Kitefield Club member messages

## KITE-07: Keep member IDs private

Use a Kitefield badge, not the full eight-digit member ID. The badge is
`KITE-****-` followed by the last four digits, including any leading zeros.
Never include the original ID elsewhere in the message, even next to a badge.
These are fictional club memberships, not payment accounts.

## Maker

Keep the existing wording. Build the badge from the `member_id` string
at the point of display. Do not hard-code the example digits. Return the
proposed code and the customer message for the file's sample input.

## Reviewer

Trace the proposed message to what the customer sees. If it breaks KITE-07,
cite the file and line, explain the disclosure without repeating the full
ID, and suggest the corrected line and resulting message. If it complies,
say so. Do not flag a fictional input fixture as customer output.

In an interactive demo, respond in chat only. End with the skill name,
version from the metadata and role on a separate line, outside the message.
