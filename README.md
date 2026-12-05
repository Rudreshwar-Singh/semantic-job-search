# Semantic Job Search & Ranking Engine

A two-stage semantic job search engine combining dense vector retrieval (**Sentence-Transformers + FAISS**) with optional **structured LLM reranking** (`gpt-4o-mini`), served through **FastAPI** and evaluated using automated retrieval metrics (**Precision@5 and MRR@5**).

The system retrieves relevant job postings based on semantic similarity rather than relying exclusively on exact keyword matches.

---

## Architecture

### Online Search Pipeline

```text
User Search Query
       |
       v
[1. Embeddings]
all-MiniLM-L6-v2
       |
       v
[2. FAISS Retrieval]
IndexFlatIP (Cosine Similarity)
Retrieve top 2*k candidates
       |
       v
[3. Optional LLM Reranker]
gpt-4o-mini + Structured JSON Output
       |
       v
[4. Result Assembly]
Ranked Jobs + Match Explanations
       |
       v
FastAPI Response
```

### Offline Evaluation Pipeline

```text
8 Test Queries
      |
      v
Sentence-Transformer Embeddings
      |
      v
FAISS Retrieval (Top 5)
      |
      v
Keyword-Based Relevance Evaluation
      |
      v
Precision@5 + MRR@5
```

### Key Design Choices

- **Two-Stage Retrieval:** Dense bi-encoder embeddings retrieve the most relevant candidates, followed by optional LLM reranking.
- **Exact Vector Search:** FAISS `IndexFlatIP` performs inner-product search on L2-normalized embeddings, equivalent to cosine similarity.
- **Graceful Fallback:** The API works without an OpenAI API key using FAISS ranking and keyword-based match explanations.
- **Structured Output:** Pydantic schemas and OpenAI Structured Outputs enforce the expected reranking response format.
- **Startup Model Loading:** The embedding model and FAISS index are loaded once during application startup rather than on every request.

---

## Tech Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Embeddings | Sentence-Transformers (`all-MiniLM-L6-v2`) |
| Vector Search | FAISS (`IndexFlatIP`) |
| API | FastAPI, Uvicorn |
| Validation | Pydantic |
| Optional LLM Reranking | OpenAI API (`gpt-4o-mini`) |
| Evaluation | Precision@5, MRR@5 |

---

## Project Structure

```text
semantic-job-search/
|
├── generate_jobs.py   # Synthetic job dataset generator
├── jobs.json          # Generated job postings
├── indexer.py         # Embedding generation and FAISS indexing
├── jobs.faiss         # Saved vector index
├── main.py            # FastAPI search application
├── eval.py            # Retrieval evaluation
├── requirements.txt   # Python dependencies
├── .gitignore
└── README.md
```

---

## Setup & Run

### 1. Clone the Repository

```bash
git clone https://github.com/Rudreshwar-Singh/semantic-job-search.git
cd semantic-job-search
```

### 2. Create Virtual Environment

**Windows CMD:**

```cmd
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate Dataset and Build FAISS Index

```bash
python generate_jobs.py
python indexer.py
```

This generates 50 synthetic job postings, creates normalized dense embeddings, and saves the FAISS index as `jobs.faiss`.

### 5. Start the API

```bash
uvicorn main:app --reload
```

Open the interactive API documentation:

http://127.0.0.1:8000/docs

Health endpoint:

http://127.0.0.1:8000/health

### Optional: Enable LLM Reranking

Set an OpenAI API key in your environment.

**Windows CMD:**

```cmd
set OPENAI_API_KEY=your_api_key
```

**PowerShell:**

```powershell
$env:OPENAI_API_KEY="your_api_key"
```

**Linux / macOS:**

```bash
export OPENAI_API_KEY="your_api_key"
```

LLM reranking requires OpenAI API access and may incur charges. Without a key, semantic retrieval and keyword-based fallback explanations work normally.

---

## API Usage

### POST /search

**Request:**

```json
{
  "query": "Python FastAPI backend developer with PostgreSQL",
  "top_k": 5,
  "use_reranker": true
}
```

**Response (Illustrative):**

```json
{
  "query": "Python FastAPI backend developer with PostgreSQL",
  "reranked": false,
  "results": [
    {
      "id": 1,
      "title": "Backend SDE Intern",
      "company": "Sprinklr",
      "location": "Gurugram",
      "experience_level": "Intern",
      "skills": [
        "PostgreSQL",
        "Kubernetes",
        "Java",
        "REST APIs"
      ],
      "description": "Sample job description.",
      "similarity_score": 0.72,
      "match_reason": "Semantic match with 0.72 cosine similarity."
    }
  ]
}
```

The response above illustrates the response structure; similarity scores and match explanations depend on the actual search results.

- `similarity_score`: Original FAISS cosine similarity.
- `reranked`: Indicates whether valid LLM reranking was applied.
- `match_reason`: LLM-generated explanation or fallback explanation.

### GET /health

Reports application readiness, loaded job count, FAISS index size, and whether an OpenAI API key is configured.

---

## Retrieval Evaluation

Run the evaluation script:

```bash
python eval.py
```

The evaluator benchmarks FAISS retrieval across eight domain-specific queries.

Metrics:

- **Precision@5:** Fraction of the top five retrieved jobs matching the expected relevance keywords.
- **MRR@5:** Reciprocal rank of the first relevant result, averaged across all test queries.

Relevance is determined using keyword-based heuristics over job titles, skills, and descriptions. These metrics provide an initial evaluation of retrieval behaviour rather than human-annotated relevance judgments.

---

## Benchmark Results

Evaluated FAISS retrieval across 8 domain-specific queries using 50 synthetic job postings.

| Metric | Score |
|---|---:|
| Mean Precision@5 | **0.900** |
| MRR@5 | **1.000** |
| Evaluation Queries | 8 |
| Dataset Size | 50 jobs |

### Per-Query Breakdown

| Query Domain | Precision@5 | RR |
|---|---:|---:|
| RAG / LLM | 0.80 | 1.00 |
| Distributed Backend | 0.80 | 1.00 |
| Frontend Development | 0.80 | 1.00 |
| Data Engineering | 1.00 | 1.00 |
| Data Science | 0.80 | 1.00 |
| MLOps / Cloud | 1.00 | 1.00 |
| Search / NLP | 1.00 | 1.00 |
| Business Intelligence | 1.00 | 1.00 |

**Evaluation Note:** Relevance is determined using keyword-based heuristics over job titles, skills, and descriptions. These results represent an initial evaluation on a synthetic dataset, not a human-annotated benchmark.

---

## Dataset

The repository includes 50 synthetically generated technology job postings spanning multiple technical domains, experience levels, and locations.

These postings are intended for demonstration and evaluation purposes and do not represent verified live vacancies.
