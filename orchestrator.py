from agents.search_agent import run_search
from agents.rank_agent import rank_results
from agents.memo_agent import summarize_results
from db.mongo_client import save_result

def run_pipeline(query):
    print("\n🔎 Searching FormD + ADV...")
    formd, adv = run_search(query)

    print("🔎 Ranking results...")
    ranked = rank_results(formd, adv)

    print("📝 Creating summary...")
    memo = summarize_results(ranked)

    print("💾 Saving to MongoDB...")
    save_result(query, memo)

    return memo
