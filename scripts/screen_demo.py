#!/usr/bin/env python3
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
# reuse matcher sample resumes if present, else local stubs
from screener.ranker import ResumeScreener

SAMPLES = [
    ("c1", "Python developer, FastAPI, Docker, AWS, NLP with spaCy"),
    ("c2", "Java Spring Boot engineer, Kafka, GCP"),
    ("c3", "Machine learning engineer, PyTorch, transformers, Python"),
]

def main():
    job = (ROOT / "data/job_posting.txt").read_text()
    for row in ResumeScreener().rank(job, SAMPLES):
        print(f"{row['score']:.3f} {row['id']} overlap={row['skill_overlap']:.2f}")

if __name__ == "__main__":
    main()
