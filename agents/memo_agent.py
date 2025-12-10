def summarize_results(results):
    """Simple local summarizer."""

    if not results:
        return "No similar investors/advisors found."

    summary = []
    for r in results:
        tb = r["_source"]["text_block"][:250].replace("\n", " ")
        summary.append(f"- ({r['type']}) Score {r['final_score']:.2f}: {tb}...")

    return "\n".join(summary)
