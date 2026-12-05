from __future__ import annotations

import json
import random
from pathlib import Path

NUM_JOBS = 50
SEED = 42
OUTPUT_PATH = Path(__file__).resolve().parent / "jobs.json"

LOCATIONS = ["Bengaluru", "Gurugram", "Remote", "Hyderabad"]
EXPERIENCE_LEVELS = ["Intern", "Fresher", "Mid"]

COMPANIES = [
    "Razorpay", "Swiggy", "Flipkart", "CRED", "Zerodha", "PhonePe",
    "Postman", "BrowserStack", "Freshworks", "Meesho", "Groww", "Zomato",
    "Zepto", "Atlassian", "Sprinklr", "Sarvam AI", "Krutrim", "Nykaa",
    "Chargebee", "Hasura", "Urban Company", "Acko", "Pine Labs", "Gupshup",
]

ROLE_TRACKS = [
    {
        "team": "Applied AI",
        "titles": {
            "Intern": ["GenAI Engineering Intern", "LLM Engineering Intern"],
            "Fresher": ["Junior AI Engineer", "Associate LLM Engineer"],
            "Mid": ["AI Engineer", "Generative AI Engineer"],
        },
        "skills": [
            "Python", "PyTorch", "LangChain", "FastAPI", "FAISS",
            "Hugging Face", "RAG", "Prompt Engineering", "Docker", "OpenAI API",
        ],
        "focuses": [
            "retrieval-augmented generation pipelines",
            "LLM evaluation and guardrail frameworks",
            "semantic search and vector indexing",
            "multi-agent orchestration workflows",
        ],
        "actions": [
            "build low-latency inference services and evaluate response quality",
            "index domain corpora and improve retrieval precision",
        ],
    },
    {
        "team": "Machine Learning",
        "titles": {
            "Intern": ["Machine Learning Intern", "Applied ML Intern"],
            "Fresher": ["Junior ML Engineer", "Machine Learning Engineer I"],
            "Mid": ["Machine Learning Engineer", "Applied ML Engineer"],
        },
        "skills": [
            "Python", "PyTorch", "Scikit-learn", "TensorFlow", "MLflow",
            "Kubernetes", "Feature Stores", "SQL", "Docker",
        ],
        "focuses": [
            "real-time ranking and recommendation models",
            "automated fraud and anomaly detection systems",
            "demand forecasting and personalization engines",
            "end-to-end model training and serving pipelines",
        ],
        "actions": [
            "train, validate, and deploy predictive models into production",
            "monitor model drift and optimize feature pipelines",
        ],
    },
    {
        "team": "Core Backend",
        "titles": {
            "Intern": ["Backend SDE Intern", "Software Engineering Intern"],
            "Fresher": ["SDE I - Backend", "Associate Backend Engineer"],
            "Mid": ["SDE II - Backend", "Backend Software Engineer"],
        },
        "skills": [
            "Python", "Go", "Java", "FastAPI", "PostgreSQL",
            "Redis", "Kafka", "Docker", "Kubernetes", "REST APIs",
        ],
        "focuses": [
            "high-throughput distributed microservices",
            "low-latency transaction and ledger APIs",
            "event-driven asynchronous processing systems",
            "resilient API gateways and caching layers",
        ],
        "actions": [
            "ship fault-tolerant services with strong observability",
            "reduce p99 latency and scale core transactional data stores",
        ],
    },
    {
        "team": "Product Engineering",
        "titles": {
            "Intern": ["Full-Stack Developer Intern", "Product Engineering Intern"],
            "Fresher": ["Associate Full-Stack Engineer", "Software Engineer I"],
            "Mid": ["Full-Stack Software Engineer", "SDE II - Full Stack"],
        },
        "skills": [
            "TypeScript", "React", "Next.js", "Node.js", "Python",
            "PostgreSQL", "GraphQL", "Docker", "Tailwind CSS",
        ],
        "focuses": [
            "customer-facing web applications and workflows",
            "internal developer and operations portals",
            "interactive SaaS analytics workspaces",
            "end-to-end product features across UI and APIs",
        ],
        "actions": [
            "deliver responsive user experiences backed by clean APIs",
            "iterate rapidly on product experiments and backend integrations",
        ],
    },
    {
        "team": "Web Platform",
        "titles": {
            "Intern": ["Frontend Engineering Intern", "UI Engineering Intern"],
            "Fresher": ["Junior Frontend Engineer", "SDE I - Frontend"],
            "Mid": ["Frontend Software Engineer", "SDE II - Frontend"],
        },
        "skills": [
            "TypeScript", "React", "Next.js", "JavaScript", "HTML5",
            "CSS3", "Redux", "Vite", "Playwright",
        ],
        "focuses": [
            "accessible component libraries and design systems",
            "high-performance single-page web applications",
            "real-time collaborative browser interfaces",
            "core web vitals and frontend bundle optimization",
        ],
        "actions": [
            "craft modular UI components and maintain automated browser tests",
            "improve rendering performance across desktop and mobile viewports",
        ],
    },
    {
        "team": "Data Platform",
        "titles": {
            "Intern": ["Data Engineering Intern", "Data Pipeline Intern"],
            "Fresher": ["Junior Data Engineer", "Associate Data Engineer"],
            "Mid": ["Data Engineer", "Analytics Platform Engineer"],
        },
        "skills": [
            "Python", "SQL", "Apache Spark", "Airflow", "dbt",
            "Snowflake", "Kafka", "AWS", "BigQuery",
        ],
        "focuses": [
            "scalable batch and streaming ETL pipelines",
            "automated data quality and lineage checks",
            "cloud data warehouse and lakehouse modeling",
            "near-real-time event ingestion architectures",
        ],
        "actions": [
            "orchestrate reliable data workflows and enforce schema contracts",
            "optimize analytical queries and reduce pipeline runtimes",
        ],
    },
    {
        "team": "Decision Science",
        "titles": {
            "Intern": ["Data Science Intern", "Applied Analytics Intern"],
            "Fresher": ["Junior Data Scientist", "Associate Data Scientist"],
            "Mid": ["Data Scientist", "Applied Data Scientist"],
        },
        "skills": [
            "Python", "SQL", "Pandas", "Scikit-learn", "XGBoost",
            "Statistics", "A/B Testing", "PySpark", "Jupyter",
        ],
        "focuses": [
            "experimentation and causal inference frameworks",
            "customer retention and lifetime value modeling",
            "dynamic pricing and marketplace optimization",
            "funnel diagnostics and statistical forecasting",
        ],
        "actions": [
            "analyze large behavioral datasets and validate hypotheses rigorously",
            "translate statistical findings into actionable product models",
        ],
    },
    {
        "team": "Business Intelligence",
        "titles": {
            "Intern": ["Data Analyst Intern", "Business Intelligence Intern"],
            "Fresher": ["Data Analyst", "Associate Business Analyst"],
            "Mid": ["Senior Data Analyst", "Analytics Engineer"],
        },
        "skills": [
            "SQL", "Python", "Power BI", "Tableau", "dbt",
            "Looker", "BigQuery", "Pandas", "Excel",
        ],
        "focuses": [
            "executive KPI dashboards and self-serve reporting",
            "product adoption and cohort retention tracking",
            "marketplace supply and demand health metrics",
            "automated operational and revenue reporting",
        ],
        "actions": [
            "build clean data marts and surface clear insights for stakeholders",
            "audit metric definitions and automate recurring reporting suites",
        ],
    },
    {
        "team": "Cloud & MLOps",
        "titles": {
            "Intern": ["MLOps Intern", "Cloud Infrastructure Intern"],
            "Fresher": ["Junior MLOps Engineer", "Associate DevOps Engineer"],
            "Mid": ["MLOps Engineer", "Platform Engineer"],
        },
        "skills": [
            "Kubernetes", "Docker", "Terraform", "AWS", "Python",
            "GitHub Actions", "Prometheus", "Ray", "Triton",
        ],
        "focuses": [
            "GPU cluster orchestration and model serving",
            "CI/CD automation for training and deployment workflows",
            "service observability, alerting, and latency SLOs",
            "infrastructure-as-code across multi-region cloud environments",
        ],
        "actions": [
            "automate container deployments and improve cluster utilization",
            "harden release pipelines and streamline developer tooling",
        ],
    },
    {
        "team": "Search & NLP",
        "titles": {
            "Intern": ["NLP Engineering Intern", "Search Relevance Intern"],
            "Fresher": ["Associate Search Engineer", "Junior NLP Engineer"],
            "Mid": ["Search & Relevance Engineer", "NLP Engineer"],
        },
        "skills": [
            "Python", "Sentence-Transformers", "FAISS", "Elasticsearch",
            "PyTorch", "FastAPI", "SpaCy", "BM25", "Hugging Face",
        ],
        "focuses": [
            "hybrid lexical and vector search ranking",
            "query understanding and named-entity extraction",
            "cross-encoder reranking and semantic matching",
            "multilingual text classification pipelines",
        ],
        "actions": [
            "tune embedding retrieval and benchmark ranking relevance offline and online",
            "serve fast semantic search endpoints across structured and unstructured data",
        ],
    },
]

OPENERS_BY_LEVEL = {
    "Intern": [
        "Join {company}'s {team} team as {article} {title} {loc_desc} and gain hands-on experience building {focus}.",
        "{company} is looking for {article} {title} ({location}) to collaborate with engineers on {focus}.",
        "As {article} {title} on the {team} team at {company} ({location}), you will help prototype and evaluate {focus}.",
    ],
    "Fresher": [
        "{company} is hiring {article} {title} {loc_desc} to help design, build, and maintain {focus}.",
        "Join the {team} group at {company} ({location}) as {article} {title} working closely with leads on {focus}.",
        "As {article} {title} at {company} {loc_desc}, you will contribute production code and tests supporting {focus}.",
    ],
    "Mid": [
        "{company} seeks an experienced {title} {loc_desc} to own the architecture and delivery of {focus}.",
        "Join {company}'s {team} team ({location}) as {article} {title} to scale and optimize {focus}.",
        "As {article} {title} at {company} {loc_desc}, you will lead technical design decisions while advancing {focus}.",
    ],
}

STACK_TEMPLATES = [
    "You will work extensively with {primary}, alongside {secondary}, to {action}.",
    "Day-to-day responsibilities include using {primary} and {secondary} to {action}.",
    "In this role, you will leverage {primary} with {secondary} to {action}.",
]

CLOSERS_BY_LEVEL = {
    "Intern": [
        "You will participate in code reviews, design discussions, and mentored sprint deliveries.",
        "Strong fundamentals in problem solving and collaborative Git workflows will help you succeed.",
    ],
    "Fresher": [
        "You will partner with cross-functional teams while growing through peer reviews and production ownership.",
        "Ideal candidates bring solid computer science fundamentals and a drive to ship reliable software.",
    ],
    "Mid": [
        "You will collaborate with product managers and peer engineers to balance reliability, speed, and business impact.",
        "Proven experience debugging production bottlenecks and championing engineering best practices is valued.",
    ],
}


def indefinite_article(phrase: str) -> str:
    if phrase.startswith(("LLM ", "MLOps ", "NLP ", "SDE ")):
        return "an"
    if phrase.startswith("UI "):
        return "a"
    return "an" if phrase[0].lower() in "aeiou" else "a"


def build_balanced_pool(items: list[str], count: int, rng: random.Random) -> list[str]:
    pool = (items * ((count // len(items)) + 1))[:count]
    rng.shuffle(pool)
    return pool


def generate_jobs(num_jobs: int = NUM_JOBS, seed: int = SEED) -> list[dict]:
    rng = random.Random(seed)
    locations = build_balanced_pool(LOCATIONS, num_jobs, rng)
    levels = build_balanced_pool(EXPERIENCE_LEVELS, num_jobs, rng)
    track_indices = build_balanced_pool(
        [str(i) for i in range(len(ROLE_TRACKS))], num_jobs, rng
    )

    seen_pairs: set[tuple[str, str]] = set()
    jobs: list[dict] = []

    for idx in range(num_jobs):
        track = ROLE_TRACKS[int(track_indices[idx])]
        level = levels[idx]
        location = locations[idx]

        # Pick a unique (title, company) pair so postings stay distinct
        for _ in range(50):
            title = rng.choice(track["titles"][level])
            company = rng.choice(COMPANIES)
            if (title, company) not in seen_pairs:
                seen_pairs.add((title, company))
                break

        skills = rng.sample(track["skills"], k=rng.randint(4, 6))
        loc_desc = "remotely" if location == "Remote" else f"in {location}"
        focus = rng.choice(track["focuses"])
        action = rng.choice(track["actions"])

        sentence_1 = rng.choice(OPENERS_BY_LEVEL[level]).format(
            article=indefinite_article(title),
            company=company,
            team=track["team"],
            title=title,
            location=location,
            loc_desc=loc_desc,
            focus=focus,
        )
        sentence_2 = rng.choice(STACK_TEMPLATES).format(
            primary=", ".join(skills[:3]),
            secondary=skills[3],
            action=action,
        )
        sentences = [sentence_1, sentence_2]
        if rng.random() < 0.7:
            sentences.append(rng.choice(CLOSERS_BY_LEVEL[level]))

        jobs.append(
            {
                "id": idx + 1,
                "title": title,
                "company": company,
                "location": location,
                "experience_level": level,
                "skills": skills,
                "description": " ".join(sentences),
            }
        )

    return jobs


def main() -> None:
    jobs = generate_jobs()
    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(jobs, f, indent=2, ensure_ascii=False)
    print(f"Generated {len(jobs)} jobs in {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
