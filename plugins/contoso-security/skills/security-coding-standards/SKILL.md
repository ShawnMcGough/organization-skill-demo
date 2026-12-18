---
name: security-coding-standards
description: Apply Contoso member privacy when drafting or reviewing pickup messages and API responses.
metadata:
  version: "4.0.0"
  guidance-sha256: "cb45aec5696fdc0d2f03c0acb9fd2af98b156328c535dc29d5152933e8036a6f"
---

# Security-coding-standards

Contoso KITE-07 v4.0.0: Protect member IDs.
Apply this rule to the Store pickup message shown to a shopper and every API response field, including nested values.
Member IDs have 8 digits. Replace the first 4 digits with asterisks. Show only the last 4 digits. Never include the full ID alongside a masked copy.

Maker: Keep member IDs as text. Derive one masked label from the input, preserving leading zeros. Reuse it wherever the member is identified. Keep the requested field names and unrelated content.

Reviewer: Inspect the actual output, not the input fixture. If a covered value breaks this standard, cite the rule ID, file, line and affected field. Explain the privacy impact and suggest a correction without repeating the full ID.
