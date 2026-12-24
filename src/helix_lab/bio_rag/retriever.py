"""BM25 ranking for biomedical literature retrieval."""

from __future__ import annotations

import math
import re
from collections import Counter
from typing import List, Sequence, Tuple

BM25_K1 = 1.5
BM25_B = 0.75
WORD_RE = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> List[str]:
    return WORD_RE.findall(text.lower())


def bm25_rank(
    query: str,
    documents: Sequence[str],
    k1: float = BM25_K1,
    b: float = BM25_B,
) -> List[Tuple[int, float]]:
    """Rank documents against query using Okapi BM25."""
    if not documents:
        return []
    tokenized = [tokenize(d) for d in documents]
    n_docs = len(tokenized)
    avgdl = sum(len(d) for d in tokenized) / max(n_docs, 1)
    q_terms = tokenize(query)

    df: Counter[str] = Counter()
    for doc in tokenized:
        for term in set(doc):
            df[term] += 1

    scores: List[Tuple[int, float]] = []
    for idx, doc in enumerate(tokenized):
        tf = Counter(doc)
        dl = len(doc)
        score = 0.0
        for term in q_terms:
            freq = tf.get(term, 0)
            if freq == 0:
                continue
            idf = math.log(1.0 + (n_docs - df[term] + 0.5) / (df[term] + 0.5))
            denom = freq + k1 * (1.0 - b + b * (dl / max(avgdl, 1e-8)))
            score += idf * ((freq * (k1 + 1.0)) / denom)
        scores.append((idx, score))
    scores.sort(key=lambda t: t[1], reverse=True)
    return scores
