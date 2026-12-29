# Legal Reasoning Lab: modified 2026-12-29; local derivative of RTR aia-rag 97a24ea9bac7. See FORK-CHANGES.md.
"""Local fork: deterministic passage packing, without model/network dependencies."""


def select_context(candidates, token_limit):
    if token_limit < 0:
        raise ValueError("Negative context budget")
    used = 0
    included = set()
    selected = []

    def decision(chunk):
        nonlocal used
        if chunk.get("missing"):
            return True, "missing_reference"
        if chunk["id"] in included:
            return True, "duplicate"
        cost = chunk["num_tokens"]
        if not isinstance(cost, int) or cost < 0:
            raise ValueError("Invalid passage token estimate")
        if used + cost > token_limit:
            return True, "context_window"
        used += cost
        included.add(chunk["id"])
        return False, ""

    for candidate in candidates:
        skipped, reason = decision(candidate)
        source = {**candidate, "skip": skipped, "skip_reason": reason,
                  "relevantChunks": []}
        for related in candidate.get("relevantChunks", []):
            if skipped:
                omit, why = True, "parent_skipped"
            else:
                omit, why = decision(related)
            source["relevantChunks"].append({**related, "skip": omit, "skip_reason": why})
        selected.append(source)
    return selected


def evidence_blockers(sources):
    """Direct annotated links are completeness requirements until explicitly reviewed."""
    included = {s.id for s in sources if not s.skip}
    included.update(r.id for s in sources for r in s.relevantChunks if not r.skip)
    blockers = []
    if not included:
        blockers.append({"reason": "no_sources"})
    for source in sources:
        if source.skip:
            continue
        for related in source.relevantChunks:
            if related.id not in included:
                blockers.append({"source_id": source.id, "target_id": related.id,
                                 "reason": related.skip_reason})
    return blockers
