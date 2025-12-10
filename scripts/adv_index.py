import pandas as pd
from elasticsearch import Elasticsearch
import tqdm

ES_HOST = "http://localhost:9200"
INDEX_NAME = "adv_10k"

client = Elasticsearch(ES_HOST)

CLEAN_CSV = "data/adv/adv_10k_cleaned.csv"
EMBED_CSV = "data/adv/adv_10k_embedded.csv"

clean_df = pd.read_csv(CLEAN_CSV)
embed_df = pd.read_csv(EMBED_CSV)

print("Loaded:", len(clean_df), "ADV rows")

for i, row in tqdm.tqdm(clean_df.iterrows(), total=len(clean_df)):
    embedding = embed_df.iloc[i].values.tolist()[1:]  # skip ID column

    doc = {
        "FilingID": row["FilingID"],
        "text_block": row["text_block"],
        "vector": embedding
    }

    client.index(index=INDEX_NAME, id=row["FilingID"], document=doc)

print("✅ ADV indexing complete")
