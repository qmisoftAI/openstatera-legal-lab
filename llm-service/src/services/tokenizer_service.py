# Legal Reasoning Lab: modified 2026-12-29; offline derivative. See FORK-CHANGES.md.
"""Offline size estimate, deliberately not an exact Qwen tokenizer.

Counts UTF-8 bytes to budget conservatively without fetching encoding tables.
An exact locally provisioned Qwen tokenizer remains a separate integration task.
"""
class TokenizerService:
    method = "utf8_bytes_estimate"

    def count_tokens(self, text):
        return len(text.encode("utf-8"))
