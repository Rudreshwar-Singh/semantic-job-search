
from __future__ import annotations

import json
from pathlib import Path

import faiss
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent
JOBS_PATH = BASE_DIR / "jobs.json"
INDEX_PATH = BASE_DIR / "jobs.faiss"
MODEL_NAME = "all-MiniLM-L6-v2"


def job_to_text(job: dict) -> str:
    skills = ", ".join(job.get("skills", []))
    return f"{job['title']}. Skills: {skills}. {job['description']}"


def build_index(
    jobs_path: Path = JOBS_PATH,
    index_path: Path = INDEX_PATH,
    model_name: str = MODEL_NAME,
) -> faiss.IndexFlatIP:
    with jobs_path.open("r", encoding="utf-8") as f:
        jobs = json.load(f)

    if not jobs:
        raise ValueError("jobs.json contains no jobs.")

    texts = [job_to_text(job) for job in jobs]
    model = SentenceTransformer(model_name)
    embeddings = model.encode(
        texts, normalize_embeddings=True, convert_to_numpy=True
    ).astype("float32")

    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)
    faiss.write_index(index, str(index_path))

    print(f"Saved FAISS index: {index.ntotal} vectors to {index_path}")
    return index


def load_index_and_jobs(
    index_path: Path = INDEX_PATH,
    jobs_path: Path = JOBS_PATH,
    model_name: str = MODEL_NAME,
) -> tuple[SentenceTransformer, faiss.Index, list[dict]]:
    with jobs_path.open("r", encoding="utf-8") as f:
        jobs = json.load(f)

    index = faiss.read_index(str(index_path))

    if index.ntotal != len(jobs):
        raise ValueError("FAISS index and jobs.json are out of sync. Rebuild the index.")

    model = SentenceTransformer(model_name)
    return model, index, jobs


if __name__ == "__main__":
    build_index()
