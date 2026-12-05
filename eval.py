
from __future__ import annotations

import re

from indexer import load_index_and_jobs

TOP_K = 5

TEST_CASES: list[dict[str, object]] = [
    {
        "query": "RAG pipelines, LangChain, and LLM evaluation",
        "keywords": ["AI", "LLM", "GenAI"],
    },
    {
        "query": "distributed microservices with Go, Kafka, and Redis",
        "keywords": ["Backend", "Software"],
    },
    {
        "query": "React, Next.js, TypeScript frontend UI components",
        "keywords": ["Frontend", "UI", "Full-Stack"],
    },
    {
        "query": "Spark, Airflow, dbt batch and streaming ETL data pipelines",
        "keywords": ["Data Engineer", "Data Pipeline", "Analytics Platform"],
    },
    {
        "query": "A/B testing, causal inference, churn modeling with XGBoost",
        "keywords": ["Data Scientist", "Data Science", "Analytics"],
    },
    {
        "query": "Kubernetes GPU cluster serving, Terraform, Prometheus CI/CD",
        "keywords": ["MLOps", "DevOps", "Platform", "Cloud"],
    },
    {
        "query": "hybrid vector search, FAISS, BM25, cross-encoder reranking",
        "keywords": ["Search", "NLP"],
    },
    {
        "query": "SQL, Power BI, Tableau executive KPI dashboards",
        "keywords": ["Analyst", "Business Intelligence", "Analytics Engineer"],
    },
]


def is_relevant(job: dict, keywords: list[str]) -> bool:
    text = " ".join([
        job["title"],
        " ".join(job["skills"]),
        job["description"],
    ]).lower()

    return any(
        re.search(rf"(?<![a-z0-9]){re.escape(kw.lower())}(?![a-z0-9])", text)
        for kw in keywords
    )


def evaluate() -> None:
    model, index, jobs = load_index_and_jobs()

    if not jobs:
        raise ValueError("No jobs available for evaluation.")

    k = min(TOP_K, len(jobs))
    precisions: list[float] = []
    reciprocal_ranks: list[float] = []

    header = (
        f"{'#':<3} {'Query':<55} "
        f"{'P@{k}':>6} {'RR':>6}  Top-1 Result"
    ).format(k=k)

    print(header)
    print("-" * len(header))

    for idx, case in enumerate(TEST_CASES, start=1):
        query = str(case["query"])
        keywords = list(case["keywords"])  # type: ignore[arg-type]

        q_vec = model.encode(
            [query],
            normalize_embeddings=True,
            convert_to_numpy=True,
        ).astype("float32")

        _, indices = index.search(q_vec, k)

        retrieved = [
            jobs[i] for i in indices[0]
            if 0 <= i < len(jobs)
        ]

        hits = [
            int(is_relevant(job, keywords))
            for job in retrieved
        ]

        p_at_k = sum(hits) / k
        rr = next(
            (1.0 / rank for rank, hit in enumerate(hits, 1) if hit),
            0.0,
        )

        precisions.append(p_at_k)
        reciprocal_ranks.append(rr)

        top_title = retrieved[0]["title"] if retrieved else "N/A"
        short_query = query if len(query) <= 53 else query[:50] + "..."

        print(
            f"{idx:<3} {short_query:<55} "
            f"{p_at_k:>6.2f} {rr:>6.2f}  {top_title}"
        )

    mean_p = sum(precisions) / len(precisions)
    mean_rr = sum(reciprocal_ranks) / len(reciprocal_ranks)

    print("-" * len(header))
    print(
        f"Summary ({len(TEST_CASES)} queries) | "
        f"Mean Precision@{k}: {mean_p:.3f} | "
        f"MRR@{k}: {mean_rr:.3f}"
    )


if __name__ == "__main__":
    evaluate()
