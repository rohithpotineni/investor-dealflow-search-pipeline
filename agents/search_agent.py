# agents/search_agent.py

from tools.elasticsearch_tool import (
    embed_local,
    hybrid_search,
    FORMD_INDEX,
    ADV_INDEX
)

def run_search(query):
    vector = embed_local(query)

    formd_hits = hybrid_search(FORMD_INDEX, query, vector)
    adv_hits = hybrid_search(ADV_INDEX, query, vector)

    return formd_hits["hits"]["hits"], adv_hits["hits"]["hits"]
