"""Aggregate and print benchmark results."""

import json
import os
import sys
from collections import defaultdict

from benchmarks.config import RESULTS_DIR


def print_report(results: list[dict], model: str = ""):
    """Print per-task accuracy, overall accuracy, abstention accuracy."""
    if not results:
        print("No results to report.")
        return

    by_task = defaultdict(list)
    abstention = []
    errors = []

    for r in results:
        # Empty answer/judge (or any pipeline failure) is an explicit error, not
        # an incorrect answer: exclude it from accuracy denominators below. A
        # label of None also means unscored (judge error path).
        if r.get("error") or r.get("label") is None:
            errors.append(r)
            continue
        qtype = r["question_type"]
        by_task[qtype].append(r["label"])
        if r.get("is_abstention"):
            abstention.append(r["label"])

    header = "LongMemEval Results"
    if model:
        header += f" — {model}"
    print(f"\n{'=' * 60}")
    print(header)
    print(f"{'=' * 60}")

    print("\nResults by task:")
    task_accs = []
    for task_type in [
        "single-session-user",
        "single-session-assistant",
        "single-session-preference",
        "multi-session",
        "temporal-reasoning",
        "knowledge-update",
    ]:
        labels = by_task.get(task_type, [])
        if labels:
            acc = sum(labels) / len(labels)
            task_accs.append(acc)
            print(f"  {task_type:30s}: {acc:.1%} ({len(labels)})")

    print(f"\n{'─' * 40}")
    if task_accs:
        print(f"  {'Task-averaged accuracy':30s}: {sum(task_accs)/len(task_accs):.1%}")

    scored = [r for r in results if not r.get("error") and r.get("label") is not None]
    all_labels = [r["label"] for r in scored]
    non_abstention = [r["label"] for r in scored if not r.get("is_abstention")]
    if all_labels:
        print(f"  {'Overall accuracy':30s}: {sum(all_labels)/len(all_labels):.1%} "
              f"(of {len(scored)} scored)")
    if non_abstention:
        print(f"  {'Non-abstention accuracy':30s}: "
              f"{sum(non_abstention)/len(non_abstention):.1%} ({len(non_abstention)})")
    if errors:
        print(f"  {'Errors (excluded)':30s}: {len(errors)} "
              f"(empty answer/judge or pipeline failure — NOT scored as incorrect)")
        for r in errors[:5]:
            detail = r.get("error") or r.get("judge_raw") or "unscored"
            print(f"    {r['question_id']}: {detail[:80]}")
        if len(errors) > 5:
            print(f"    … {len(errors) - 5} more")
        error_types = defaultdict(int)
        for r in errors:
            error_types[r.get("question_type", "unknown")] += 1
        print("    by type: " + ", ".join(
            f"{task} {count}" for task, count in sorted(error_types.items())
        ))

    if abstention:
        print(f"  {'Abstention accuracy':30s}: {sum(abstention)/len(abstention):.1%} ({len(abstention)})")

    print(f"  {'Total questions':30s}: {len(results)}")
    print(f"{'=' * 60}\n")


def save_results(results: list[dict], run_id: str, model: str, provenance=None):
    """Save results JSON to disk."""
    os.makedirs(RESULTS_DIR, exist_ok=True)
    model_slug = model.replace("/", "_")
    path = os.path.join(RESULTS_DIR, f"{run_id}_{model_slug}.json")
    with open(path, "w") as f:
        data = {"run_id": run_id, "model": model, "results": results}
        if provenance is not None:
            data["provenance"] = provenance
        json.dump(data, f, indent=2)
    print(f"Results saved to {path}")
    return path


def load_and_print(path: str):
    """Load results from file and print report."""
    with open(path) as f:
        data = json.load(f)
    print_report(data["results"], model=data.get("model", ""))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m benchmarks.longmemeval.report <results_file.json>")
        sys.exit(1)
    load_and_print(sys.argv[1])
