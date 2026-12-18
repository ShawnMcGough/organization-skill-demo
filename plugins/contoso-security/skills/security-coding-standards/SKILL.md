---
name: security-coding-standards
description: Apply Contoso member privacy when drafting or reviewing pickup messages.
metadata:
  version: "3.0.0"
  guidance-sha256: "09bd24361507c5895f3ce9106f3a0b5a9c8e9d326fc2dad9a68669e20e930249"
---

# Security-coding-standards

Contoso KITE-07 v3.0.0: Protect member IDs.
Apply this rule to the Store pickup message shown to a shopper.
Member IDs have 8 digits. Replace the first 4 digits with asterisks. Show only the last 4 digits. Never include the full ID alongside a masked copy.

Maker: Keep member IDs as text. Derive one masked label from the input, preserving leading zeros. Reuse it wherever the member is identified. Keep the requested field names and unrelated content.

Reviewer: Inspect the actual output, not the input fixture. If a covered value breaks this standard, cite the rule ID, file, line and affected field. Explain the privacy impact and suggest a correction without repeating the full ID.
