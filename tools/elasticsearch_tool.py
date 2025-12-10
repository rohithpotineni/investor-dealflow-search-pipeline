# tools/elasticsearch_tool.py

from elasticsearch import Elasticsearch
from sentence_transformers import SentenceTransformer
import numpy as np

client = Elasticsearch("http://localhost:9200")

FORMD_INDEX = "formd_10k"
ADV_INDEX = "adv_10k"

client = Elasticsearch("http://host.docker.internal:9200")


# Load local transformer model (same as indexing)
model = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")

def embed_local(text):
    """Return a 768-dim MPNet embedding."""
    vec = model.encode(text)
    return vec.tolist()

def hybrid_search(index, query, vector):
    """Hybrid = BM25 + vector scoring"""
    body = {
        "size": 5,
        "query": {
            "script_score": {
                "query": { "match": { "text_block": query }},
                "script": {
                    "source": """
                        cosineSimilarity(params.query_vector, 'vector') +
                        0.3 * _score
                    """,
                    "params": {"query_vector": vector}
                }
            }
        }
    }
    return client.search(index=index, body=body)
