Investor Deal Flow Search Pipeline

Semantic Search + Elasticsearch + Embeddings + Airflow DAG + MongoDB + LLM Agents

A complete end-to-end system that automatically finds investor–startup matches using SEC FormD + ADV filings, semantic embeddings, Elasticsearch vector search, LLM ranking, summarization agents, API server, and pipeline automation with Apache Airflow.

---

Project Overview

This system answers real investor-startup discovery queries like:

* “AI startups raising seed round in healthcare”
* “Fintech early-stage investors in US”
* “Climate tech seed funding opportunities”

It does so through:

1. Data ingestion (FormD + ADV CSVs)
2. Embedding generation (SentenceTransformer)
3. Vector indexing (Elasticsearch 8.15+)
4. Semantic + keyword hybrid search
5. LLM Agents

   * Search Agent
   * Ranking Agent
   * Memo/Summary Agent
6. Pipeline Orchestration (orchestrator.py)
7. REST API server (api_server.py)
8. Airflow DAG automation
9. Result storage in MongoDB for audit/history

---

Architecture Diagram

```
          +-------------------------+
          |      Airflow DAG        |
          |  scheduled_investor_*   |
          +------------+------------+
                       |
                       v
          +------------+------------+
          |        API Server       |
          |      (Flask, port 5000) |
          +------------+------------+
                       |
                       v
          +------------+------------+
          |      Orchestrator       |
          |   (run_pipeline())      |
          +------------+------------+
            /        |         \
           v         v          v
   +--------+   +--------+   +--------+
   | Search |   |  Rank  |   | Summary|
   | Agent  |   | Agent  |   | Agent  |
   +--------+   +--------+   +--------+
         \        |        /
          \       |       /
           v      v      v
      +-----------------------+
      | Elasticsearch Cluster |
      |  (FormD + ADV index)  |
      +----------+------------+
                 |
                 v
      +------------------------+
      |     MongoDB Storage    |
      |   (search_logs collection)
      +------------------------+
```

---

Folder Structure

```
2025Q4_elastic_project/
│
├── agents/
│   ├── search_agent.py
│   ├── rank_agent.py
│   ├── memo_agent.py
│
├── scripts/
│   ├── formd_index_es.py
│   ├── adv_index_es.py
│   ├── formd_embed.py
│   ├── adv_embed.py
│   ├── semantic_search.py
│
├── data/
│   ├── FormD_10k_cleaned.csv
│   ├── ADV_master_cleaned.csv
│   └── embeddings files...
│
├── db/
│   └── mongo_client.py
│
├── tools/
│   ├── elasticsearch_tool.py
│   ├── mongo_helper.py
│
├── orchestrator.py
├── api_server.py
├── main.py
├── agno.toml
└── requirements.txt
```

---

Core Components

1. Elasticsearch Vector Indexing

* Sentence-Transformer embeddings (all-mpnet-base-v2)
* FormD + ADV datasets
* 100+ dimensional vectors stored in ES
* Hybrid search = Full-text + Vector cosine similarity
* Queries hit both indexes → merged + ranked

---

2. LLM Agents

Search Agent

* Calls Elasticsearch
* Retrieves FormD + ADV candidates
* Performs filtering, cleanup

Rank Agent

* Uses LLM to:

  * Score each document
  * Identify investor relevance
  * Re-rank the list intelligently

Memo Agent

* Converts results into a readable summary
* Perfect for dashboards or investment memos

---

3. Orchestrator

`orchestrator.py` connects everything:

```
run_search() → rank_results() → summarize_results()
```

Returns a final dictionary with:

* original query
* full ranked results
* summary memo

---

4. API Server (Flask)

Exposes `/run_pipeline`:

Example POST:

```json
{
  "query": "AI startups raising seed round in healthcare"
}
```

Returns:

* ranked results
* summary memo
* MongoDB is updated automatically

---

5. MongoDB Storage

Saved documents include:

```json
{
  "query": "...",
  "result": "...",
  "timestamp": "..."
}
```

Database: `investor_results`
Collection: `search_logs`

---

6. Airflow DAG Automation

Runs the pipeline hourly:

* Sends each query to API server
* Logs output
* Stores result in MongoDB
* Fully automated investor-monitoring workflow

DAG name:
`scheduled_investor_match`

---

How to Run (Local Setup)

1. Start Elasticsearch**

```sh
docker run -d \
  --name es \
  -p 9200:9200 \
  -e discovery.type=single-node \
  -e xpack.security.enabled=false \
  docker.elastic.co/elasticsearch/elasticsearch:8.15.0
```

2. Index FormD + ADV data**

```sh
python scripts/formd_index_es.py
python scripts/adv_index_es.py
```

3. Start MongoDB

```sh
docker run -d \
  --name mongodb \
  -p 27017:27017 \
  -e MONGO_INITDB_ROOT_USERNAME=admin \
  -e MONGO_INITDB_ROOT_PASSWORD=admin123 \
  mongo:7
```
4. Run API Server

```sh
python api_server.py
```

5. To test the pipeline

```sh
curl -X POST http://127.0.0.1:5000/run_pipeline \
 -H "Content-Type: application/json" \
 -d '{"query":"AI startups raising seed round in healthcare"}'
```

6. Run Airflow UI

Visit:

```
http://localhost:8080
```

Enable DAG:

```
scheduled_investor_match
```

---

What This Project Demonstrates

 data engineering

* CSV cleaning
* Embedding generation
* Index creation

 Vector search + Elasticsearch mastery

* Dense vectors
* Hybrid scoring
* Full-stack search system

Agents + LLM workflow

* Search
* Ranking
* Memo generation

API + Automation

* Flask API
* Airflow scheduling
* MongoDB persistence
