"""Unit tests for the isolated CED evaluation helpers (no ced.cpp binary needed)."""

import importlib.util
from pathlib import Path

import numpy as np

PROBE_PATH = (
    Path(__file__).resolve().parents[1]
    / "experiments"
    / "ced_audio_tagging"
    / "ced_tagging_probe.py"
)
_spec = importlib.util.spec_from_file_location("ced_tagging_probe", PROBE_PATH)
probe = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(probe)


def test_parse_classify_output_sorts_and_skips_header():
    stdout = (
        "# clip.wav (1.0s)\n"
        "0.51  Music\n"
        "0.93  Chicken, rooster\n"
        "0.07  Rain\n"
    )
    tags = probe.parse_classify_output(stdout)
    assert [label for label, _ in tags] == ["Chicken, rooster", "Music", "Rain"]
    assert tags[0][1] == 0.93


def test_parse_classify_output_respects_top_k():
    stdout = "\n".join(f"0.{i:02d}  Label {i}" for i in range(10))
    assert len(probe.parse_classify_output(stdout, top_k=3)) == 3


def test_target_hit_is_case_insensitive_and_rank_limited():
    tags = [("Music", 0.9), ("Guitar", 0.8), ("Speech", 0.7)]
    assert probe.target_hit(tags, ("guitar",)) is True
    assert probe.target_hit(tags, ("guitar",), k=1) is False
    assert probe.target_hit(tags, ("piano",)) is False


def test_jaccard_and_cosine():
    assert probe.jaccard(["a", "b"], ["b", "c"]) == 1 / 3
    assert probe.jaccard([], []) == 0.0
    assert probe.cosine_similarity([1.0, 0.0], [1.0, 0.0]) == 1.0
    assert probe.cosine_similarity([0.0, 0.0], [1.0, 1.0]) == 0.0


def test_spectral_features_centroid_of_sine():
    sr = 48000
    t = np.arange(sr) / sr
    signal = 0.5 * np.sin(2 * np.pi * 1000 * t)
    feats = probe.spectral_features(signal, sr)
    assert abs(feats["centroid_hz"] - 1000) < 50
    assert feats["flatness"] < 0.05


def test_baseline_labels_are_non_semantic():
    assert probe.baseline_labels({"rms": 0.0, "centroid_hz": 0.0, "flatness": 0.0})[0] == "Silence"
    assert probe.baseline_labels({"rms": 0.2, "centroid_hz": 5000.0, "flatness": 0.9})[0] == (
        "Broadband noise"
    )
    assert probe.baseline_labels({"rms": 0.5, "centroid_hz": 1000.0, "flatness": 0.01})[0] == (
        "Tonal sound"
    )
