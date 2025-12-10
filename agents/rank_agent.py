def score_item(hit):
    """Score hit using cosine score + BM25 + heuristics."""
    s = hit["_score"]

    text = hit["_source"]["text_block"].lower()

    # Small bonus if healthcare appears
    if "health" in text:
        s += 0.15

    # Bonus if AI terms appear
    if "ai" in text or "machine learning" in text:
        s += 0.15

    return s


def rank_results(formd_hits, adv_hits):
    """Combine and rerank results."""
    combined = []

    for h in formd_hits:
        h["final_score"] = score_item(h)
        h["type"] = "FormD"
        combined.append(h)

    for h in adv_hits:
        h["final_score"] = score_item(h)
        h["type"] = "ADV"
        combined.append(h)

    combined = sorted(combined, key=lambda x: x["final_score"], reverse=True)

    return combined[:10]
