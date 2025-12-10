# scripts/formd_index.py

import pandas as pd
from elasticsearch import Elasticsearch
from tqdm import tqdm
import json

ES_HOST = "http://localhost:9200"
INDEX_NAME = "formd_10k"

client = Elasticsearch(ES_HOST)

# Load your cleaned 10k FormD file
CLEAN_CSV = "data/formd/formd_10k_cleaned.csv"
clean_df = pd.read_csv(CLEAN_CSV, low_memory=False)

print(f"Loaded: {len(clean_df)} FormD rows")

# -----------------------------
# CREATE INDEX
# -----------------------------
mapping = {
    "mappings": {
        "properties": {
            "accession_number": {"type": "keyword"},
            "text_block": {"type": "text"},
            "vector": {
                "type": "dense_vector",
                "dims": 768,
                "index": True,
                "similarity": "l2_norm",
                "index_options": {
                    "type": "int8_hnsw",
                    "m": 16,
                    "ef_construction": 100
                }
            }
        }
    }
}

# Delete old index
if client.indices.exists(index=INDEX_NAME):
    client.indices.delete(index=INDEX_NAME)

# Create new index
client.indices.create(index=INDEX_NAME, body=mapping)

# -----------------------------
# INDEX DOCUMENTS
# -----------------------------
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")

for i, row in tqdm(clean_df.iterrows(), total=len(clean_df)):
    text = row["text_block"] if isinstance(row["text_block"], str) else ""

    embedding = model.encode(text).tolist()

    doc = {
        "accession_number": str(row["ACCESSIONNUMBER"]),
        "text_block": text,
        "vector": embedding
    }

    client.index(index=INDEX_NAME, id=str(i), body=doc)

print("✅ FormD indexing complete")
