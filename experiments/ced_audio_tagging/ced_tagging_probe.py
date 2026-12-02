#!/usr/bin/env python3
"""Isolated evaluation: does CED (ced.cpp) acoustic tagging add value to memdio?

memdio stores text as synthetic tones (one frequency per 20 ms slot, 200-4100 Hz)
inside FLAC blobs. CED is an AudioSet sound-event tagger. This script tests two
questions with no changes to production behaviour:

1. Can CED recover the *semantic content* of a memory from its memdio audio?
   -> generate memdio clips for semantically different texts, tag them, and
      measure target-label hits, top-1 label agreement and pairwise similarity
      of the full 527-class score vectors.
2. Does CED distinguish *real* sounds? (sanity control, public-domain clips
   shipped in the ced.cpp repository).

A trivial spectral baseline (RMS / spectral centroid / spectral flatness) is
included as the cheap alternative.

Requirements: numpy, a built `ced-cli`, and GGUF models from
https://huggingface.co/mudler/ced-gguf. Nothing in this script is imported by
memdio itself.

Usage:
    python experiments/ced_audio_tagging/ced_tagging_probe.py \
        --ced-cli /tmp/cederp/build/examples/cli/ced-cli \
        --model tiny=/tmp/ced-models/ced-tiny-q8_0.gguf \
        --model base=/tmp/ced-models/ced-base-q8_0.gguf \
        --clips-dir /tmp/cederp/benchmarks/demo/clips \
        --out-dir experiments/ced_audio_tagging
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import time
import wave
from pathlib import Path

import numpy as np

# Commit of https://github.com/localai-org/ced.cpp this harness was validated
# against. The actual checkout is detected at run time and compared below so a
# rebuilt binary cannot silently drift from the reported version.
CED_CPP_PINNED_COMMIT = "736a4ee46a31d4ff38b41add65ce0f2cf1aaa05f"

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from memdio.core.encoder import BinaryEncoder  # noqa: E402
from memdio.core.multichannel import MultiChannelEncoder  # noqa: E402

# Text memories with deliberately distinct semantic content. Targets are
# distinctive AudioSet labels (generic "Music" is excluded on purpose: synthetic
# tones are always called Music, which would mask a failure).
TEXTS = {
    "ced_text_dog": ("The dog barked loudly by the river at sunset.", ("dog", "bark")),
    "ced_text_guitar": ("She played a jazz guitar solo on stage.", ("guitar",)),
    "ced_text_thunder": ("A thunderstorm rolled over the city last night.", ("thunder",)),
    "ced_text_baby": ("The baby cried until the ambulance arrived.", ("baby", "cry", "infant")),
    "ced_text_traffic": ("Heavy city traffic blocked the intersection.", ("traffic", "vehicle")),
    "ced_text_rain": ("Rain drummed on the roof all afternoon.", ("rain",)),
}

# Public-domain clips from ced.cpp's own benchmark set (see its SOURCES.md).
REAL_CLIPS = {
    "guitar": ("guitar.wav", ("guitar",)),
    "rooster": ("rooster.wav", ("rooster", "chicken")),
    "thunder": ("thunder.wav", ("thunder", "rain")),
}

def detect_ced_cpp_commit(cli_path: Path, explicit_dir: Path | None = None) -> tuple[str | None, str | None]:
    """Resolve the HEAD commit of the ced.cpp checkout containing ``ced-cli``.

    Walks up from the binary (e.g. ``<repo>/build/examples/cli/ced-cli``) or uses
    ``explicit_dir``. Returns ``(commit, checkout_root)`` or ``(None, None)`` when
    no git checkout is found, so the report never silently claims a version.
    """
    start = (explicit_dir or cli_path.resolve().parent).resolve()
    for candidate in (start, *start.parents):
        if (candidate / ".git").exists():
            proc = subprocess.run(
                ["git", "-C", str(candidate), "rev-parse", "HEAD"],
                capture_output=True,
                text=True,
                check=False,
            )
            if proc.returncode == 0:
                return proc.stdout.strip(), str(candidate)
            return None, str(candidate)
    return None, None


def write_wav(path: Path, signal: np.ndarray, sample_rate: int) -> None:
    """Write a mono float signal in [-1, 1] as 16-bit PCM WAV."""
    pcm = (np.clip(signal, -1.0, 1.0) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(pcm.tobytes())


def read_wav_mono(path: Path) -> tuple[np.ndarray, int]:
    """Read a PCM WAV as float64 mono in [-1, 1]."""
    with wave.open(str(path), "rb") as wf:
        n_channels = wf.getnchannels()
        width = wf.getsampwidth()
        sample_rate = wf.getframerate()
        raw = wf.readframes(wf.getnframes())
    if width != 2:
        raise ValueError(f"{path}: only 16-bit PCM is supported, got {width * 8}-bit")
    data = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0
    if n_channels > 1:
        data = data.reshape(-1, n_channels).mean(axis=1)
    return data, sample_rate


def parse_classify_output(stdout: str, top_k: int = 527) -> list[tuple[str, float]]:
    """Parse `ced-cli classify` lines: `<score>  <label>`.

    Returns (label, score) sorted by descending score, capped at `top_k`.
    """
    scores: list[tuple[str, float]] = []
    for line in stdout.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            continue
        try:
            score = float(parts[0])
        except ValueError:
            continue
        scores.append((parts[1].strip(), score))
    scores.sort(key=lambda item: item[1], reverse=True)
    return scores[:top_k]


def target_hit(tags: list[tuple[str, float]], targets: tuple[str, ...], k: int = 5) -> bool:
    """True if any target substring appears in the first k labels (case-insensitive)."""
    labels = [label.lower() for label, _ in tags[:k]]
    return any(t.lower() in label for t in targets for label in labels)


def cosine_similarity(a: list[float], b: list[float]) -> float:
    va, vb = np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)
    denom = np.linalg.norm(va) * np.linalg.norm(vb)
    return float(va @ vb / denom) if denom else 0.0


def jaccard(labels_a: list[str], labels_b: list[str]) -> float:
    """Jaccard overlap of two top-5 label sets (content discrimination proxy)."""
    a, b = set(labels_a), set(labels_b)
    return len(a & b) / len(a | b) if (a | b) else 0.0


def spectral_features(signal: np.ndarray, sample_rate: int) -> dict[str, float]:
    """Cheap baseline features: RMS, spectral centroid, spectral flatness."""
    rms = float(np.sqrt(np.mean(np.square(signal)))) if signal.size else 0.0
    if signal.size < 2:
        return {"rms": rms, "centroid_hz": 0.0, "flatness": 0.0}
    spectrum = np.abs(np.fft.rfft(signal * np.hanning(signal.size)))
    freqs = np.fft.rfftfreq(signal.size, 1.0 / sample_rate)
    total = spectrum.sum()
    centroid = float((spectrum * freqs).sum() / total) if total else 0.0
    mag = spectrum + 1e-12
    flatness = float(np.exp(np.mean(np.log(mag))) / np.mean(mag))
    return {"rms": rms, "centroid_hz": centroid, "flatness": flatness}


def baseline_labels(feats: dict[str, float]) -> list[str]:
    """Three-rule spectral baseline; deliberately non-semantic."""
    if feats["rms"] < 0.01:
        return ["Silence", "Noise"]
    if feats["flatness"] > 0.50:
        return ["Broadband noise", "Static"]
    if feats["flatness"] < 0.05:
        return ["Tonal sound", "Beep"]
    return ["Mixed sound", "Sound effect"]


def run_ced(cli: Path, model: Path, wav: Path, threads: int) -> tuple[list[tuple[str, float]], float]:
    """Run one classify invocation; return all 527 scores and wall-clock seconds."""
    start = time.perf_counter()
    proc = subprocess.run(
        [str(cli), "classify", str(model), str(wav), "--top-k", "527", "--threads", str(threads)],
        capture_output=True,
        text=True,
        check=False,
    )
    elapsed = time.perf_counter() - start
    if proc.returncode != 0:
        raise RuntimeError(f"ced-cli failed on {wav}: {proc.stderr.strip()}")
    return parse_classify_output(proc.stdout), elapsed


def generate_memdio_clips(out_dir: Path) -> list[dict]:
    """Encode every text with the two production encoders at 48 kHz."""
    clips = []
    for name, (text, targets) in TEXTS.items():
        for enc_name, encoder in (
            ("mc", MultiChannelEncoder()),
            ("binary", BinaryEncoder()),
        ):
            signal = encoder.encode(text)
            path = out_dir / f"{name}_{enc_name}.wav"
            write_wav(path, signal, 48000)
            clips.append(
                {
                    "name": f"{name}_{enc_name}",
                    "group": "memdio",
                    "path": path,
                    "duration_s": len(signal) / 48000,
                    "targets": targets,
                    "text": text,
                }
            )
    return clips


def control_clips(out_dir: Path) -> list[dict]:
    """Silence / pure tone / white noise controls."""
    sr = 48000
    n = sr * 3
    rng = np.random.default_rng(0)
    specs = {
        "ced_ctrl_silence": np.zeros(n),
        "ced_ctrl_tone1k": 0.5 * np.sin(2 * np.pi * 1000 * np.arange(n) / sr),
        "ced_ctrl_noise": rng.normal(0, 0.2, n),
    }
    out = []
    for name, sig in specs.items():
        path = out_dir / f"{name}.wav"
        write_wav(path, sig, sr)
        out.append(
            {
                "name": name,
                "group": "control",
                "path": path,
                "duration_s": len(sig) / sr,
                "targets": (),
                "text": None,
            }
        )
    return out


def evaluate_model(label: str, cli: Path, model: Path, clips: list[dict], threads: int) -> dict:
    """Tag every clip once and compute accuracy/latency/similarity metrics."""
    results = []
    vectors = {}
    top5_sets = {}
    for clip in clips:
        tags, wall = run_ced(cli, model, clip["path"], threads)
        vectors[clip["name"]] = [score for _, score in tags]
        top5_sets[clip["name"]] = [label for label, _ in tags[:5]]
        results.append(
            {
                "name": clip["name"],
                "group": clip["group"],
                "duration_s": round(clip["duration_s"], 3),
                "top5": [{"label": lab, "score": round(sc, 4)} for lab, sc in tags[:5]],
                "top1": tags[0][0] if tags else None,
                "top1_score": round(tags[0][1], 4) if tags else None,
                "n_scores_ge_0_1": sum(1 for _, s in tags if s >= 0.1),
                "target_hit_at_5": target_hit(tags, tuple(clip["targets"])),
                "target_hit_at_1": target_hit(tags, tuple(clip["targets"]), k=1),
                "classify_wall_s": round(wall, 4),
            }
        )

    groups: dict[str, dict] = {}
    for group in ("memdio", "real", "control"):
        members = [r for r in results if r["group"] == group]
        if not members:
            continue
        if group in ("memdio", "real"):
            hit5 = sum(r["target_hit_at_5"] for r in members) / len(members)
            hit1 = sum(r["target_hit_at_1"] for r in members) / len(members)
            groups[group] = {
                "n": len(members),
                "target_hit_at_5_rate": round(hit5, 3),
                "target_hit_at_1_rate": round(hit1, 3),
                "unique_top1_labels": len({r["top1"] for r in members}),
                "median_wall_s": round(float(np.median([r["classify_wall_s"] for r in members])), 4),
            }
        else:
            groups[group] = {
                "n": len(members),
                "labels": {r["name"]: r["top5"][:3] for r in members},
            }

    # Pairwise cosine similarity inside each semantic group. If CED encodes text
    # content, semantically different memdio clips should be dissimilar.
    similarity = {}
    for group, names in {
        "memdio": [c["name"] for c in clips if c["group"] == "memdio"],
        "real": [c["name"] for c in clips if c["group"] == "real"],
    }.items():
        vals = [
            cosine_similarity(vectors[a], vectors[b])
            for i, a in enumerate(names)
            for b in names[i + 1 :]
        ]
        jaccards = [
            jaccard(top5_sets[a], top5_sets[b])
            for i, a in enumerate(names)
            for b in names[i + 1 :]
        ]
        if vals:
            similarity[group] = {
                "mean_pairwise_cosine": round(float(np.mean(vals)), 4),
                "mean_top5_jaccard": round(float(np.mean(jaccards)), 4),
                "min_cosine": round(float(np.min(vals)), 4),
                "max_cosine": round(float(np.max(vals)), 4),
                "pairs": len(vals),
            }

    return {"model": label, "clips": results, "groups": groups, "similarity": similarity}


def codec_cost(iterations: int = 15) -> dict:
    """Time memdio's own encode/decode path on the probe texts (no CED involved)."""
    timings = {}
    for enc_name, encoder in (("multichannel", MultiChannelEncoder()), ("binary", BinaryEncoder())):
        enc_times, dec_times, durations = [], [], []
        for text, _ in TEXTS.values():
            # Warm caches once, then take the median of `iterations` runs.
            encoder.decode(encoder.encode(text))
            for _ in range(iterations):
                start = time.perf_counter()
                signal = encoder.encode(text)
                mid = time.perf_counter()
                decoded = encoder.decode(signal)
                end = time.perf_counter()
                assert decoded == text, "round-trip mismatch in codec cost benchmark"
                enc_times.append(mid - start)
                dec_times.append(end - mid)
                durations.append(len(signal) / 48000)
        timings[enc_name] = {
            "encode_median_ms": round(float(np.median(enc_times)) * 1000, 2),
            "decode_median_ms": round(float(np.median(dec_times)) * 1000, 2),
            "clip_duration_s": round(float(np.mean(durations)), 3),
            "iterations": len(enc_times),
        }
    return timings


def baseline_report(clips: list[dict]) -> dict:
    """Run the spectral baseline and time it."""
    rows = []
    latencies = []
    for clip in clips:
        if clip["group"] == "control" or not clip["path"].exists():
            continue
        signal, sr = read_wav_mono(clip["path"])
        start = time.perf_counter()
        feats = spectral_features(signal, sr)
        elapsed = time.perf_counter() - start
        latencies.append(elapsed)
        labels = baseline_labels(feats)
        rows.append(
            {
                "name": clip["name"],
                "group": clip["group"],
                "top1": labels[0],
                "target_hit_at_5": target_hit([(lab, 1.0) for lab in labels], tuple(clip["targets"])),
                "features": {k: round(v, 4) for k, v in feats.items()},
                "wall_s": round(elapsed, 5),
            }
        )
    groups = {}
    for group in ("memdio", "real"):
        members = [r for r in rows if r["group"] == group]
        if members:
            groups[group] = {
                "n": len(members),
                "target_hit_at_5_rate": round(
                    sum(r["target_hit_at_5"] for r in members) / len(members), 3
                ),
            }
    return {
        "method": "RMS + spectral centroid + spectral flatness, 3 heuristic labels",
        "median_wall_s": round(float(np.median(latencies)), 6) if latencies else None,
        "clips": rows,
        "groups": groups,
    }


def collect_assets(
    clips_dir: Path, work_dir: Path
) -> list[dict]:
    """Copy public-domain clips from a ced.cpp checkout into the work dir."""
    clips = []
    for name, (filename, targets) in REAL_CLIPS.items():
        src = clips_dir / filename
        if not src.exists():
            raise FileNotFoundError(f"missing real clip {src}")
        dst = work_dir / f"ced_real_{name}.wav"
        shutil.copyfile(src, dst)
        clips.append(
            {
                "name": f"ced_real_{name}",
                "group": "real",
                "path": dst,
                "duration_s": 0.0,  # filled after reading
                "targets": targets,
                "text": None,
            }
        )
        signal, sr = read_wav_mono(dst)
        clips[-1]["duration_s"] = len(signal) / sr
    return clips


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ced-cli", required=True, type=Path)
    parser.add_argument(
        "--model", action="append", default=[], metavar="NAME=PATH",
        help="model label and GGUF path, repeatable (e.g. tiny=/path/ced-tiny-q8_0.gguf)",
    )
    parser.add_argument("--clips-dir", required=True, type=Path,
                        help="ced.cpp benchmarks/demo/clips directory")
    parser.add_argument("--ced-cpp-dir", default=None, type=Path,
                        help="ced.cpp checkout root (default: inferred from --ced-cli)")
    parser.add_argument("--out-dir", default=Path(__file__).resolve().parent, type=Path)
    parser.add_argument("--work-dir", default=None, type=Path,
                        help="where to write generated WAVs (default: <out-dir>/ced_audio)")
    parser.add_argument("--threads", default=4, type=int)
    args = parser.parse_args()

    models: list[tuple[str, Path]] = []
    for spec in args.model:
        if "=" not in spec:
            parser.error(f"--model must be NAME=PATH, got {spec!r}")
        label, path = spec.split("=", 1)
        models.append((label, Path(path).expanduser()))
    if not models:
        parser.error("at least one --model is required")

    work_dir = args.work_dir or (args.out_dir / "ced_audio")
    work_dir.mkdir(parents=True, exist_ok=True)

    actual_commit, checkout_root = detect_ced_cpp_commit(args.ced_cli, args.ced_cpp_dir)
    source_verified = actual_commit is not None and actual_commit == CED_CPP_PINNED_COMMIT
    if actual_commit is None:
        print(
            "WARNING: could not determine the ced.cpp commit; report will mark the "
            "source version as unverified.",
            file=sys.stderr,
        )
    elif not source_verified:
        print(
            f"WARNING: ced.cpp checkout is {actual_commit}, but this harness was "
            f"validated against {CED_CPP_PINNED_COMMIT}.",
            file=sys.stderr,
        )

    clips = generate_memdio_clips(work_dir)
    clips += control_clips(work_dir)
    clips += collect_assets(args.clips_dir, work_dir)

    report = {
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "ced_cpp_repo": "https://github.com/localai-org/ced.cpp",
        "ced_cpp_version": actual_commit or CED_CPP_PINNED_COMMIT,
        "ced_cpp_version_pinned": CED_CPP_PINNED_COMMIT,
        "ced_cpp_version_verified": source_verified,
        "ced_cpp_checkout": checkout_root,
        "model_repo": "https://huggingface.co/mudler/ced-gguf",
        "machine": {
            "platform": sys.platform,
            "python": sys.version.split()[0],
            "numpy": np.__version__,
        },
        "models": [{"label": label, "path": str(path), "size_bytes": path.stat().st_size}
                   for label, path in models],
        "threads": args.threads,
        "clips": [
            {
                "name": c["name"],
                "group": c["group"],
                "duration_s": round(c["duration_s"], 3),
                "targets": list(c["targets"]),
                "text": c["text"],
            }
            for c in clips
        ],
        "ced": {},
        "memdio_codec_cost": codec_cost(),
        "baseline": baseline_report(clips),
    }
    for label, path in models:
        report["ced"][label] = evaluate_model(label, args.ced_cli, path, clips, args.threads)

    out_json = args.out_dir / "ced_eval_results.json"
    out_json.write_text(json.dumps(report, indent=2) + "\n")

    lines = ["# CED acoustic-tagging evaluation — raw results", ""]
    lines.append(f"Generated: {report['generated_at_utc']}  |  threads: {args.threads}")
    lines.append("")
    for clip in report["clips"]:
        lines.append(
            f"- `{clip['name']}` ({clip['group']}, {clip['duration_s']}s)"
            + (f" text={clip['text']!r}" if clip["text"] else "")
        )
    for label, data in report["ced"].items():
        lines += ["", f"## Model: {label}", "", "| clip | group | top-5 tags | wall s |", "|---|---|---|---|"]
        for r in data["clips"]:
            tags = ", ".join(f"{t['label']} {t['score']:.3f}" for t in r["top5"])
            lines.append(f"| {r['name']} | {r['group']} | {tags} | {r['classify_wall_s']:.3f} |")
        lines += ["", "```json", json.dumps(data["groups"], indent=2), "```", ""]
        lines += ["```json", json.dumps(data["similarity"], indent=2), "```"]
    (args.out_dir / "ced_eval_results.md").write_text("\n".join(lines) + "\n")
    print(f"wrote {out_json} and ced_eval_results.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
