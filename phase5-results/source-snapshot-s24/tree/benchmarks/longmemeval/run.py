"""LongMemEval benchmark runner for memdio.

Usage:
    python -m benchmarks.longmemeval.run                          # all models
    python -m benchmarks.longmemeval.run --model openai/gpt-4o    # single OpenRouter model
    python -m benchmarks.longmemeval.run --provider openai --limit 5
    python -m benchmarks.longmemeval.run --resume <run_id>        # resume
    python -m benchmarks.longmemeval.run --limit 10               # quick test with 10 questions
    python -m benchmarks.longmemeval.run --workers 8              # parallel LLM calls
"""

import argparse
import json
import os
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed

os.environ["TOKENIZERS_PARALLELISM"] = "false"

from benchmarks.config import (
    ANSWER_MODELS,
    CHECKPOINTS_DIR,
    JUDGE_MODEL,
    OPENAI_ANSWER_MODELS,
    OPENAI_JUDGE_MODEL,
)
from benchmarks.longmemeval.answer import (
    classify_question,
    distill_context,
    expand_query,
    generate_answer,
    get_client,
)
from benchmarks.longmemeval.download import load_dataset
from benchmarks.longmemeval.evaluate import evaluate_single, get_judge_client
from benchmarks.longmemeval.extract import (
    extract_facts,
    extract_model,
    extraction_enabled,
)
from benchmarks.longmemeval.ingest import cleanup_bench_dirs, ingest_question
from benchmarks.longmemeval.report import print_report, save_results
from benchmarks.longmemeval.provenance import build_provenance
from benchmarks.longmemeval.search import _needs_exhaustive, format_context, hybrid_search
from memdio.core.preference import (
    enabled as preference_profile_enabled,
    load_profile,
    render as render_preference_profile,
    select_relevant,
)


def save_checkpoint(run_id: str, model: str, completed: dict, results: list[dict], provenance=None):
    """Save checkpoint for resume capability."""
    os.makedirs(CHECKPOINTS_DIR, exist_ok=True)
    path = os.path.join(CHECKPOINTS_DIR, f"{run_id}_{model.replace('/', '_')}.json")
    with open(path, "w") as f:
        data = {"completed": completed, "results": results}
        if provenance is not None:
            data["provenance"] = provenance
        json.dump(data, f)
    return path


def load_checkpoint(run_id: str, model: str, provenance=None) -> tuple[dict, list[dict]]:
    """Load checkpoint if exists."""
    path = os.path.join(CHECKPOINTS_DIR, f"{run_id}_{model.replace('/', '_')}.json")
    if os.path.exists(path):
        with open(path) as f:
            data = json.load(f)
        previous = data.get("provenance")
        if provenance is not None and data.get("completed"):
            if previous is None:
                # Historical results cannot be retroactively certified.
                provenance["prior_checkpoint_unverified"] = True
                print("WARNING: legacy checkpoint has no provenance; resumed results are unverified.")
            else:
                if previous.get("prior_checkpoint_unverified"):
                    provenance["prior_checkpoint_unverified"] = True
                if previous != provenance:
                    raise ValueError("Checkpoint provenance differs from current run; use a new run ID.")
        return data["completed"], data["results"]
    return {}, []


ERR_MSG_LIMIT = 120


def _error_str(type_name: str, exc: BaseException) -> str:
    """Compact "Type: message" for error rows.

    Provider SDK errors can carry multi-kilobyte response bodies; keep only the
    exception type name and a bounded slice of the message so checkpoints and
    reports stay readable. The type name is always included so operators can
    still distinguish an empty provider response from a code/config failure.
    """
    msg = str(exc)
    if len(msg) > ERR_MSG_LIMIT:
        msg = msg[:ERR_MSG_LIMIT] + "...(truncated)"
    return f"{type_name}: {msg}"


def result_status(result: dict) -> str:
    """One-word progress label; pipeline errors are distinct from scored failures."""
    if result.get("error"):
        return "ERROR"
    return "PASS" if result.get("label") else "FAIL"


def process_question(
    question: dict,
    model: str,
    answer_client,
    judge_client,
    provider: str,
    judge_model: str,
    run_id: str | None = None,
) -> dict:
    """Process a single question: ingest -> search -> answer -> evaluate.

    Designed to run in a thread pool. Each question gets its own isolated DB. When
    the V4 bundle is active, per-attempt extraction telemetry is captured (run_id,
    question_id, source ordinal, prompt/session hashes, latency) and appended to the
    telemetry JSONL file (see ``write_extract_record`` in ``extract.py``).
    """
    qid = question["question_id"]
    qtype = question.get("question_type", "unknown")
    sessions = question.get("haystack_sessions", [])
    dates = question.get("haystack_dates", [])

    try:
        if extraction_enabled():
            emodel = extract_model()
            def _extractor(text, date, _i, _c=answer_client, _m=emodel, _p=provider):
                # Thread run_id, question_id and the session ordinal into every
                # telemetry record so the design §6 log is complete per attempt.
                return extract_facts(
                    _c, _m, text, date, provider=_p, question_id=qid,
                    run_id=run_id, source_ordinal=_i,
                )
            storage, db_dir, created_base, sidecar_path = ingest_question(
                question, extractor=_extractor
            )
        else:
            storage, db_dir, created_base, sidecar_path = ingest_question(question)
    except Exception as e:
        return {
            "question_id": qid, "question_type": qtype,
            "is_abstention": "_abs" in qid, "label": None,
            "error": f"ingest: {_error_str(type(e).__name__, e)}",
            "sidecar_path": None,
        }

    try:
        # LLM query expansion for exhaustive queries — category questions need
        # instance terms ("Domino's") that share no surface form with the
        # category ("food delivery services").
        extra_terms = None
        if os.getenv("MEMDIO_QUERYEXPAND") == "1" and _needs_exhaustive(question["question"]):
            default_expand = "gpt-4o-mini" if provider == "openai" else "google/gemini-2.5-flash"
            expand_model = os.getenv("MEMDIO_EXPAND_MODEL", default_expand)
            extra_terms = expand_query(
                answer_client, expand_model, question["question"], provider=provider
            )

        search_results = hybrid_search(storage, question["question"], extra_terms=extra_terms)
        context = format_context(search_results, query=question["question"])
        # Opt-in preference profile: inject only topic-matched user preferences.
        # No match means no profile, so behavior falls back to the control path.
        preference_profile = None
        if (
            preference_profile_enabled()
            and classify_question(question["question"]) == "preference"
        ):
            matched = select_relevant(
                load_profile(db_dir), question["question"], max_items=3
            )
            preference_profile = render_preference_profile(matched) or None

        if os.getenv("MEMDIO_DISTILL") == "1":
            distill_model = os.getenv("MEMDIO_DISTILL_MODEL", "google/gemini-2.5-flash")
            context = distill_context(
                answer_client, distill_model,
                question["question"], context,
                question_date=question.get("question_date", ""),
                provider=provider,
            )

        hypothesis = generate_answer(
            answer_client, model,
            question["question"], context,
            question_date=question.get("question_date", ""),
            provider=provider,
            preference_profile=preference_profile,
        )

        eval_result = evaluate_single(
            judge_client,
            question_id=qid,
            question_type=qtype,
            question=question["question"],
            reference_answer=question["answer"],
            hypothesis=hypothesis,
            provider=provider,
            judge_model=judge_model,
        )
        eval_result["hypothesis"] = hypothesis
        eval_result["num_memories_found"] = len(search_results)
        eval_result["sidecar_path"] = sidecar_path
        return eval_result

    except Exception as e:
        # Unscored error row: label=None (not False) so this main-pipeline
        # failure is consistent with the ingest and worker error rows. It
        # carries an ``error`` key, so the reporter excludes it from every
        # accuracy denominator regardless; the change is a normalization.
        return {
            "question_id": qid, "question_type": qtype,
            "is_abstention": "_abs" in qid, "label": None,
            "error": _error_str(type(e).__name__, e),
            "sidecar_path": sidecar_path,
        }
    finally:
        storage.close()
        cleanup_bench_dirs(db_dir, created_base)


def filter_by_types(dataset: list[dict], types: list[str] | None) -> list[dict]:
    """Select exact question types, preserving input order; no types is a no-op."""
    if not types:
        return dataset
    allowed = set(types)
    return [question for question in dataset if question.get("question_type") in allowed]


def stratified_sample(dataset: list[dict], n: int, seed: int = 42) -> list[dict]:
    """Deterministically sample n questions balanced across question_type.

    Round-robins across the task types (seeded shuffle within each), so a small
    subset still exercises every LongMemEval task type. Stable for a given
    (n, seed), so baseline and treatment runs draw an identical question set.
    """
    import random
    from collections import defaultdict

    groups: dict[str, list[dict]] = defaultdict(list)
    for q in dataset:
        groups[q["question_type"]].append(q)

    rng = random.Random(seed)
    for g in groups.values():
        rng.shuffle(g)

    types = sorted(groups)
    idx = {t: 0 for t in types}
    picked: list[dict] = []
    while len(picked) < n and any(idx[t] < len(groups[t]) for t in types):
        for t in types:
            if len(picked) >= n:
                break
            if idx[t] < len(groups[t]):
                picked.append(groups[t][idx[t]])
                idx[t] += 1
    picked.sort(key=lambda q: q["question_id"])
    return picked


def run_benchmark(
    model: str,
    run_id: str,
    limit: int | None = None,
    workers: int = 8,
    provider: str = "openrouter",
    judge_model: str = JUDGE_MODEL,
    stratified: int | None = None,
    seed: int = 42,
    question_types: list[str] | None = None,
):
    """Run full benchmark pipeline with parallel execution."""
    print(f"\n{'=' * 60}")
    print(f"  LongMemEval Benchmark — {model}")
    print(f"  Provider: {provider} | Judge: {judge_model}")
    print(f"  Run ID: {run_id} | Workers: {workers}")
    if workers > 8:
        # The design protocol caps workers at 8; more has caused OOM (10).
        print("  WARNING: workers > 8 exceeds the validated maximum; OOM risk.")
    print(f"{'=' * 60}\n")

    dataset = load_dataset()
    dataset = filter_by_types(dataset, question_types)
    if question_types:
        print(f"Filtered to {len(dataset)} questions of types: {', '.join(question_types)}")
    if stratified:
        dataset = stratified_sample(dataset, stratified, seed)
    elif limit:
        dataset = dataset[:limit]
    print(f"Loaded {len(dataset)} questions")

    provenance = build_provenance(model, provider, judge_model, workers, limit, stratified, seed, question_types, dataset)
    completed, results = load_checkpoint(run_id, model, provenance)
    if completed:
        print(f"Resuming from checkpoint: {len(completed)} already completed")

    # Filter out already completed
    pending = [(i, q) for i, q in enumerate(dataset) if q["question_id"] not in completed]
    print(f"Pending: {len(pending)} questions")

    if not pending:
        print("Nothing to do.")
        print_report(results, model=model)
        return results

    answer_client = get_client(provider)
    judge_client = get_judge_client(provider)

    start_time = time.time()
    # Count only dataset questions present in the checkpoint (a legacy
    # checkpoint may contain IDs from a different selection).
    done_count = sum(1 for q in dataset if q["question_id"] in completed)
    total = len(dataset)

    # Process in batches to avoid overwhelming CPU/memory
    batch_size = workers
    for batch_start in range(0, len(pending), batch_size):
        batch = pending[batch_start:batch_start + batch_size]

        with ThreadPoolExecutor(max_workers=workers) as executor:
            future_to_q = {}
            for idx, question in batch:
                future = executor.submit(
                    process_question,
                    question,
                    model,
                    answer_client,
                    judge_client,
                    provider,
                    judge_model,
                    run_id=run_id,
                )
                future_to_q[future] = (idx, question)

            for future in as_completed(future_to_q):
                _idx, question = future_to_q[future]
                qid = question["question_id"]
                qtype = question.get("question_type", "unknown")

                try:
                    result = future.result()
                except Exception as e:
                    # A worker can fail outside process_question's own guards
                    # (e.g. storage cleanup). Record it as an explicit error so
                    # one bad question never aborts a paid campaign.
                    result = {
                        "question_id": qid, "question_type": qtype,
                        "is_abstention": "_abs" in qid, "label": None,
                        "error": f"worker: {_error_str(type(e).__name__, e)}",
                    }

                results.append(result)
                completed[qid] = True
                done_count += 1

                status = result_status(result)
                error = f" ({result['error'][:40]})" if result.get("error") else ""
                memories = result.get("num_memories_found", "?")
                print(f"[{done_count}/{total}] {qid} ({qtype}) {status} (memories: {memories}){error}", flush=True)

                # Persist after every question. An interrupt or crash mid-batch
                # must not discard completed (and paid) LLM work.
                save_checkpoint(run_id, model, completed, results, provenance)

    elapsed = time.time() - start_time
    actual_processed = len(pending)
    rate = elapsed / actual_processed if actual_processed else 0
    print(f"\nCompleted {actual_processed} questions in {elapsed:.1f}s ({rate:.2f}s/question)")

    save_checkpoint(run_id, model, completed, results, provenance)
    save_results(results, run_id, model, provenance)
    print_report(results, model=model)
    return results


def main():
    from dotenv import load_dotenv
    load_dotenv()
    parser = argparse.ArgumentParser(description="LongMemEval benchmark for memdio")
    parser.add_argument("--provider", choices=["openrouter", "openai"], default="openrouter", help="Model provider to use")
    parser.add_argument("--model", type=str, help="Single model to test (default: all)")
    parser.add_argument("--models", type=str, help="Comma-separated model list to test one by one")
    parser.add_argument("--judge-model", type=str, help="Judge model override")
    parser.add_argument("--resume", type=str, help="Resume from run ID")
    parser.add_argument("--run-id", type=str, help="Explicit run ID (takes precedence over --resume)")
    parser.add_argument("--question-types", type=str, help="Comma-separated exact question types to include")
    parser.add_argument("--limit", type=int, help="Limit to first N questions (for testing)")
    parser.add_argument("--stratified", type=int, help="Sample N questions balanced across task types")
    parser.add_argument("--seed", type=int, default=42, help="Seed for stratified sampling (default: 42)")
    parser.add_argument("--workers", type=int, default=8, help="Parallel workers for LLM calls (default: 8)")
    args = parser.parse_args()

    run_id = args.run_id or args.resume or str(uuid.uuid4())[:8]
    question_types = (
        [t.strip() for t in args.question_types.split(",") if t.strip()]
        if args.question_types else None
    )
    if args.models:
        models = [m.strip() for m in args.models.split(",") if m.strip()]
    elif args.model:
        models = [args.model]
    elif args.provider == "openai":
        models = OPENAI_ANSWER_MODELS
    else:
        models = ANSWER_MODELS

    judge_model = args.judge_model or (
        OPENAI_JUDGE_MODEL if args.provider == "openai" else JUDGE_MODEL
    )

    all_results = {}
    for model in models:
        results = run_benchmark(
            model,
            run_id,
            limit=args.limit,
            workers=args.workers,
            provider=args.provider,
            judge_model=judge_model,
            stratified=args.stratified,
            seed=args.seed,
            question_types=question_types,
        )
        all_results[model] = results

    if len(all_results) > 1:
        print(f"\n{'=' * 60}")
        print("  CROSS-MODEL COMPARISON")
        print(f"{'=' * 60}")
        for model, results in all_results.items():
            scored = [r for r in results if not r.get("error") and r.get("label") is not None]
            labels = [r["label"] for r in scored]
            acc = sum(labels) / len(labels) if labels else 0
            n_err = len(results) - len(scored)
            suffix = f" ({n_err} errors excluded)" if n_err else ""
            print(f"  {model:45s}: {acc:.1%}{suffix}")
        print(f"{'=' * 60}\n")


if __name__ == "__main__":
    main()
