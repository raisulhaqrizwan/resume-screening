"""Hybrid ranking: embedding similarity + skill overlap."""
from typing import List, Tuple
import numpy as np
from .skills import extract_skills, skill_overlap

class ResumeScreener:
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2", skill_weight: float = 0.4):
        self.model_name = model_name
        self.skill_weight = skill_weight
        self._model = None

    def _load(self):
        if self._model is None:
            from sentence_transformers import SentenceTransformer
            self._model = SentenceTransformer(self.model_name)

    def rank(self, job: str, resumes: List[Tuple[str, str]]):
        self._load()
        job_skills = extract_skills(job)
        ids = [r[0] for r in resumes]
        texts = [r[1] for r in resumes]
        emb = np.asarray(self._model.encode([job] + texts, normalize_embeddings=True))
        job_vec, res_vecs = emb[0], emb[1:]
        sem = res_vecs @ job_vec
        results = []
        for i, rid in enumerate(ids):
            ov = skill_overlap(job_skills, extract_skills(texts[i]))
            score = (1 - self.skill_weight) * float(sem[i]) + self.skill_weight * ov
            results.append({"id": rid, "score": score, "skill_overlap": ov, "semantic": float(sem[i])})
        return sorted(results, key=lambda x: -x["score"])
