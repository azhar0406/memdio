import numpy as np
import pytest

from memdio.core.multichannel import MultiChannelEncoder


class TestMultiChannelEncoder:
    def test_ascii_round_trip(self):
        enc = MultiChannelEncoder()
        text = "Hello, World! 12345"
        assert enc.decode(enc.encode(text)) == text

    def test_unicode_round_trip(self):
        enc = MultiChannelEncoder()
        text = "Meeting at 3pm in Thane"
        assert enc.decode(enc.encode(text)) == text

    def test_large_text(self):
        enc = MultiChannelEncoder()
        text = "The quick brown fox. " * 500
        assert enc.decode(enc.encode(text)) == text

    def test_corruption_recovery(self):
        enc = MultiChannelEncoder()
        text = "Error correction test with multi-channel encoding." * 3
        signal = enc.encode(text)

        rng = np.random.default_rng(42)
        n = int(len(signal) * 0.03)
        indices = rng.choice(len(signal), n, replace=False)
        signal[indices] += rng.uniform(-0.2, 0.2, n)

        assert enc.decode(signal) == text

    def test_smaller_signal_than_single_channel(self):
        from memdio.core.encoder import BinaryEncoder
        mc = MultiChannelEncoder()
        sc = BinaryEncoder()
        text = "x" * 1000
        assert len(mc.encode(text)) < len(sc.encode(text))

    def test_truncated_raises(self):
        enc = MultiChannelEncoder()
        signal = enc.encode("test")
        with pytest.raises(ValueError):
            enc.decode(signal[: len(signal) // 4])

    def test_unicode_sample_regression(self):
        # Regression: a representative unicode sample previously failed the CRC
        # because a 6-bit value step (~14.3 Hz) was finer than the native rfft bin
        # (~50 Hz at the default 960-sample segment), so the peak-detection
        # mis-assigned a low non-zero value (val=1 -> val=0), corrupting the
        # payload. Decoding must now recover the exact text.
        enc = MultiChannelEncoder()
        text = (
            "On March 15, 2025 the team shipped v2.1. Priest bought 12 units of the "
            "orange chair for $240. Remember: prefer dark roasts, avoid oat milk."
        )
        assert enc.decode(enc.encode(text)) == text
        assert enc.decode(
            enc.encode("こんにちは 🌍 café — multibyte unicode survives the FLAC round-trip.")
        ) == "こんにちは 🌍 café — multibyte unicode survives the FLAC round-trip."

    def test_multibyte_unicode_round_trip(self):
        enc = MultiChannelEncoder()
        text = "こんにちは 🌍 café — multibyte unicode survives the FLAC round-trip."
        assert enc.decode(enc.encode(text)) == text

    @pytest.mark.parametrize(
        "length", [1, 2, 3, 10, 30, 45, 55, 61, 62, 63, 64, 100, 128, 200, 300]
    )
    def test_ascii_across_lengths(self, length):
        # Reproduces the pre-fix failure at payloads of ~62 bytes (and everywhere
        # else); each length stresses a different slot/byte-boundary alignment.
        enc = MultiChannelEncoder()
        text = "A" * length
        assert enc.decode(enc.encode(text)) == text

    @pytest.mark.parametrize(
        "text",
        [
            "a",
            "ÿ",          # 0xFF single-byte high value
            "�",          # replacement char
            "a" * 61,     # just under the historically-failing length
            "a" * 63,     # just over the historically-failing length
        ],
    )
    def test_high_value_bytes_round_trip(self, text):
        enc = MultiChannelEncoder()
        assert enc.decode(enc.encode(text)) == text

    def test_seed_randomized_mixed_round_trip(self):
        # The codec fix changes decode behaviour for ALL data, not just the
        # historically-failing alignment. A seeded randomized round-trip over mixed
        # ASCII / high-bit / multibyte inputs of many lengths locks in the fix and
        # catches future regressions (the stronger 400-sample evidence was manual;
        # this deterministic subset is committed).
        import random
        enc = MultiChannelEncoder()
        rng = random.Random(20261205)
        charset = (
            "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 "
            "àéèêëôîïç —–()-[]{}<>:;,.!?/\\@#$%&*+="
            "こんにちは🌍café"
        )
        for _ in range(120):
            length = rng.randint(1, 256)
            text = "".join(rng.choice(charset) for _ in range(length))
            assert enc.decode(enc.encode(text)) == text
