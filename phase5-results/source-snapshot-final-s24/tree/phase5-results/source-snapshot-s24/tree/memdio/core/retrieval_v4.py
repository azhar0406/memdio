"""Experimental protected retrieval; private to the opt-in V4 trial.

This module does not implement extraction provenance or benchmark telemetry.
"""
from __future__ import annotations

import logging
import math
import re
from datetime import datetime

from memdio.core.rerank import reciprocal_rank_fusion
from memdio.core.validators import validate_query

logger = logging.getLogger(__name__)
_UPDATE = re.compile(r"\b(?:now (?:have|has|own)|bought another|acquired another|updated to|total(?:s|ed)?|currently (?:have|has|own)|added another)\b", re.I)
_WORD = re.compile(r"[a-z0-9]{3,}")
_STOP = frozenset("the and for how many much what when where was were did does have has had user total now bought another with from this that their they are you your".split())


def _date(value):
    if not value:
        return None
    value = str(value).strip()
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
    except ValueError:
        pass
    for fmt in ("%Y/%m/%d", "%Y/%m/%d %H:%M", "%Y/%m/%d %H:%M:%S", "%m/%d/%Y", "%m/%d/%Y %H:%M"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def _fts(storage, query, limit, fact):
    query = validate_query(query)
    words = query.strip().split()
    if not words:
        return []
    match = " OR ".join('"' + w.replace('"', '""') + '"' for w in words)
    predicate = "m.tags = 'fact'" if fact else "(m.tags IS NULL OR m.tags != 'fact')"
    rows = storage._conn.execute(
        "SELECT m.id, m.content, m.created_at, m.tags, m.event_date, m.document_date "
        "FROM memories_fts f JOIN memories m ON f.id = m.id "
        f"WHERE memories_fts MATCH ? AND m.is_current = 1 AND {predicate} ORDER BY rank LIMIT ?",
        (match, limit),
    ).fetchall()
    return [dict(zip(("id", "content", "created_at", "tags", "event_date", "document_date"), row)) for row in rows]


def _resolve(storage, items):
    ids = list(dict.fromkeys(r["id"] for r in items))
    tags = {}
    for start in range(0, len(ids), 400):
        batch = ids[start:start + 400]
        if not batch:
            continue
        placeholders = ",".join("?" for _ in batch)
        for row in storage._conn.execute(
            f"SELECT id, tags FROM memories WHERE is_current = 1 AND id IN ({placeholders})", batch
        ):
            tags[row[0]] = row[1]
    return [{**r, "tags": tags[r["id"]]} for r in items if r["id"] in tags]


def _semantic(storage, query, target, need_raw):
    """Expand the vector scan until pools are full, exhausted, or bounded."""
    out = []
    try:
        corpus_size = storage._conn.execute("SELECT COUNT(*) FROM memories").fetchone()[0]
    except Exception:
        corpus_size = None
    for size in (120, 240, 480, 960):
        try:
            found = storage.semantic_search(query, top_k=size)
            out = _resolve(storage, found)
        except Exception:
            logger.debug("V4 semantic candidate search unavailable", exc_info=True)
            break
        facts = sum(r.get("tags") == "fact" for r in out)
        raw = sum(r.get("tags") != "fact" for r in out)
        # A short public result does not necessarily mean the vector index is
        # exhausted: superseded records can consume its internal scan window.
        exhausted = len(found) < size and corpus_size is not None and size >= corpus_size
        if exhausted or (facts >= target and (not need_raw or raw >= target)):
            break
    logger.debug("V4 semantic scan returned %d candidates", len(out))
    return out


def _boosted(ids_scores, results, query):
    terms = set(_WORD.findall(query.lower())) - _STOP
    eligible = {}
    for doc_id, _ in ids_scores:
        item = results[doc_id]
        content = item.get("content", "")
        date = _date(item.get("document_date"))
        if item.get("tags") == "fact" and date and _UPDATE.search(content) and terms & set(_WORD.findall(content.lower())):
            eligible[doc_id] = date
    dates = sorted(set(eligible.values()))
    denominator = max(1, len(dates) - 1)
    percentile = {d: i / denominator if len(dates) > 1 else 0 for i, d in enumerate(dates)}
    return sorted(ids_scores, key=lambda row: row[1] * (1 + .1 * percentile.get(eligible.get(row[0]), 0)), reverse=True)


def protected_search(storage, query, top_k, *, fact_only, exhaustive=False, extra_terms=(), max_items=80, max_raw=20, related=False):
    """Return bounded, tag-resolved RRF results with protected raw slots."""
    if top_k <= 0:
        return []
    target = min(240, max(120, top_k * 6))
    pools = []
    for fact in (True, False):
        try:
            pools.append(_fts(storage, query, target, fact))
        except Exception:
            logger.debug("V4 FTS candidate search failed", exc_info=True)
            pools.append([])
    semantic = _semantic(storage, query, target, need_raw=not fact_only or exhaustive)
    if exhaustive:
        for term in extra_terms:
            for fact in (True, False):
                try:
                    pools.append(_fts(storage, term, target, fact))
                except Exception:
                    logger.debug("V4 expanded FTS search failed", exc_info=True)
    pools.append(semantic)
    results = {}
    ranks = []
    raw_ranks = []
    for pool in pools:
        ranking, raw = [], []
        for item in pool:
            tag = item.get("tags")
            results.setdefault(item["id"], item)
            ranking.append(item["id"])
            if tag != "fact":
                raw.append(item["id"])
        ranks.append(list(dict.fromkeys(ranking)))
        raw_ranks.append(list(dict.fromkeys(raw)))
    scored = reciprocal_rank_fusion(ranks)
    combined = _boosted(scored, results, query)
    raw_rank = [doc_id for doc_id, _ in reciprocal_rank_fusion(raw_ranks)]
    fact_original = [d for d, _ in scored if results[d].get("tags") == "fact"]
    fact_rank = [d for d, _ in combined if results[d].get("tags") == "fact"]
    # Preserve the unboosted top 30 before filling the remaining fact budget.
    protected_facts = set(fact_original[:30])
    extras = [d for d in fact_rank if d not in protected_facts][:60 - len(protected_facts)]
    selected = protected_facts | set(extras)
    fact_rank = [d for d in fact_rank if d in selected]
    if fact_only and not fact_rank:
        fact_only = False
    if exhaustive:
        raw_budget = max(0, min(20, max_raw, max_items))
        raw_selected = raw_rank[:raw_budget]
        facts = fact_rank[:max(0, min(60, max_items - len(raw_selected)))]
        ids = facts + raw_selected
    elif fact_only:
        ids = fact_rank[:60]
    else:
        raw_selected = set(raw_rank[:math.ceil(top_k / 2)])
        ordered = [d for d, _ in combined]
        selected = set(raw_selected)
        for doc_id in ordered:
            if len(selected) >= top_k:
                break
            selected.add(doc_id)
        ids = [d for d in ordered if d in selected][:top_k]
    if related and ids:
        try:
            extras = storage.get_related_memories(ids)
            seen = set(ids)
            for item in extras:
                if item["id"] in seen:
                    continue
                is_fact = item.get("tags") == "fact"
                facts_count = sum(results[d].get("tags") == "fact" for d in ids)
                raw_count = len(ids) - facts_count
                if exhaustive:
                    permitted = (len(ids) < max_items and
                                 (facts_count < 60 if is_fact else raw_count < min(20, max_raw)))
                elif fact_only:
                    permitted = is_fact and len(ids) < 60
                else:
                    permitted = len(ids) < top_k + 5
                if not permitted:
                    continue
                results[item["id"]] = item
                seen.add(item["id"])
                ids.append(item["id"])
        except Exception:
            logger.debug("V4 relation expansion failed", exc_info=True)
    logger.debug("V4 protected retrieval facts=%d raw=%d total=%d", sum(results[d].get("tags") == "fact" for d in ids), sum(results[d].get("tags") != "fact" for d in ids), len(ids))
    return [results[d] for d in ids]
