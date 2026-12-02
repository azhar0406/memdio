# CED acoustic tagging vs memdio — isolated evaluation

**Status:** experiment only. Nothing here is imported by production memdio code.
**Decision:** do **not** integrate CED into memdio today. memdio's "audio" is a
synthetic tone encoding of text; CED classifies real-world sound events. On
memdio-generated audio CED never recovered the memory's content (target hit@5
0/12 for tiny, 1/12 by chance for base), while it hit 3/3 on real public-domain
clips. CED is a capable tagger aimed at a different data type.

## 1. What memdio audio actually is

`memdio/core/encoder.py` and `memdio/core/multichannel.py` map UTF-8 → zlib →
Reed–Solomon → one frequency per 20 ms slot (200–4100 Hz, 48 kHz), normalised to
[-1, 1] and stored as FLAC. There is no speech, music or environmental sound in
the signal: it is a data-carrying sequence of windowed sine tones. Retrieval is
by text embedding or FTS over decoded text (`memdio/core/storage.py`), not by
listening to the blob.

## 2. What ced.cpp / CED is

[ced.cpp](https://github.com/localai-org/ced.cpp) (commit `736a4ee`, MIT) is a
C++17/ggml port of Xiaomi's CED audio taggers. It takes any WAV (mono, resampled
to 16 kHz internally), computes a log-mel spectrogram and predicts independent
probabilities over the 527-class AudioSet ontology. Output is multi-label:
`Speech`, `Music`, `Dog`, `Thunder`, `Alarm`, … It runs on CPU (and ggml GPU
backends) with no Python at inference.

## 3. Use-case fit

| memdio use case | Does CED help? | Why |
| --- | --- | --- |
| Store/retrieve text memories as FLAC tones | No | The signal contains no acoustic event; tags are artefacts of the tone encoding. |
| Compress/verify memory blobs | No | CED outputs semantic labels, not bit-level integrity; memdio already uses CRC32 + Reed–Solomon. |
| Search text memories by meaning | No | Tags would be generated from tone artefacts, not from the text, and would add a 527-class vector per memory. |
| Tag *real* audio the user might attach later (voice memo, recording) | Possibly, as a new feature | CED is accurate and cheap on real audio (3/3 target hit@5 here), but memdio has no real-audio ingestion path today. This would be a separate product decision, not an optimisation of the current codec. |
| Classify the *content* of a voice memo for retrieval | Possibly | Requires storing the recording alongside (or instead of) the tone blob and building an audio-tag index; out of scope for this evaluation. |

The mismatch is structural: memdio encodes **text as sound**, CED interprets
**sound as events**. The only defensible integration would be a new
real-audio-ingestion feature, which does not exist in the current product.

## 4. License, models, hardware

- **ced.cpp code:** MIT (repository `LICENSE`, © 2026 ced.cpp authors).
- **GGUF weights:** Apache-2.0 (`mudler/ced-gguf` model card; converted from
  `mispeech/ced-*`, also Apache-2.0).
- **Upstream CED training code:** GPL-3.0 (`RicherMans/CED`). It is not linked
  into ced.cpp inference, but redistributing derived *code* from upstream would
  carry GPL obligations; redistributing the Apache-2.0 weights does not.
- **AudioSet ontology:** 527 labels from Google AudioSet (ontology published
  under CC BY 4.0); no AudioSet audio is redistributed here.
- **Model sizes:** tiny 5.5M params (6 MB q8_0 / 11 MB f16), mini 9.6M (11/19 MB),
  small 22M (23/42 MB), base 86M (88/165 MB; f32 328 MB).
- **Runtime:** CPU-only is enough. Measured on Apple M1 Pro (10 cores, macOS
  27.2.1, arm64), 4 threads: CED tiny q8_0 ≈ 2.2 ms per 1.2 s clip / 11.4 ms per
  6 s clip; base q8_0 ≈ 13.2 ms / 71.7 ms. Peak RAM reported upstream: 111 MB
  (base q8_0) to 354 MB (base f32).
- **Build:** CMake + a C++17 compiler; `git clone --recursive`, then
  `cmake -B build -DCED_BUILD_CLI=ON && cmake --build build -j`. On macOS the
  default Accelerate/BLAS path built cleanly; no extra dependencies.

## 5. Benchmark

### Method

`ced_tagging_probe.py`:

1. Encodes six semantically distinct text memories ("dog barked by the river",
   "jazz guitar solo", "thunderstorm", "baby cried / ambulance", "city traffic",
   "rain on the roof") with **both** production encoders
   (`MultiChannelEncoder` and `BinaryEncoder`) at 48 kHz → 12 memdio clips.
2. Adds three controls: silence, a 1 kHz sine, white noise.
3. Copies the three public-domain real clips shipped in ced.cpp's
   `benchmarks/demo/clips` (guitar / rooster / thunder).
4. Runs `ced-cli classify … --top-k 527 --threads 4` once per clip for
   `ced-tiny-q8_0` and `ced-base-q8_0`, parses the full score vector, and records
   wall time including process start + model load. It also resolves the actual
   ced.cpp checkout with `git rev-parse HEAD` (walking up from `--ced-cli`, or
   `--ced-cpp-dir`) and records `ced_cpp_version` plus
   `ced_cpp_version_verified` against the pinned commit, so the reported version
   cannot silently drift from the binary that produced the numbers.
5. Quality metric: does a **distinctive target label** (e.g. `dog`/`bark`,
   `thunder`, `rooster`) appear in the top-5 (and top-1)? Generic `Music` is
   excluded because every tone clip is tagged Music, which would hide failure.
6. Content-discrimination metric: mean pairwise Jaccard overlap of top-5 label
   sets within a group, plus pairwise cosine of the 527-dim score vectors.
7. Baseline: a trivial spectral tagger (RMS + spectral centroid + spectral
   flatness → Silence / Broadband noise / Tonal sound / Mixed sound), timed on
   the same clips. It is deliberately non-semantic and represents "cheap
   features instead of a model".
8. Codec cost: median encode/decode time of both memdio encoders over the same
   texts (90 runs each).

### Results (exact, from `ced_eval_results.json`)

| model | group | n | target hit@5 | target hit@1 | unique top-1 labels | mean top-5 Jaccard | median CLI wall / clip |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ced-tiny q8_0 | memdio | 12 | **0.000** | 0.000 | 2 (`Music`, `Synthesizer`) | 0.536 | 37.4 ms (0.4–1.3 s clips) |
| ced-tiny q8_0 | real | 3 | **1.000** | 0.667 | 3 | 0.000 | 32.3 ms (6 s clips) |
| ced-base q8_0 | memdio | 12 | **0.083** (1/12, `Vehicle` rank 2 on the traffic text — chance) | 0.000 | 2 | 0.505 | 58.6 ms |
| ced-base q8_0 | real | 3 | **1.000** | 0.667 | 3 | 0.000 | 118.7 ms |
| spectral baseline | memdio | 12 | 0.000 | 0.000 | 1 (`Tonal sound`) | — | 2.1 ms |
| spectral baseline | real | 3 | 0.000 | 0.000 | 1 (`Mixed sound`) | — | 2.1 ms |

`median CLI wall` includes process start + model load + one classify. It is
copied from the committed `ced_eval_results.json` (`groups.*.median_wall_s` and
`baseline.median_wall_s`) for this run and varies with machine load; the
in-process `ced-cli bench` numbers below are the stable comparison.

Example memdio tags (tiny q8_0):

| memory text | top-5 tags |
| --- | --- |
| "The dog barked loudly by the river…" (MC) | Music .79, Musical instrument .54, Synthesizer .36, Cacophony .28, Guitar .20 |
| "A thunderstorm rolled over the city…" (MC) | Music .43, Effects unit .30, Distortion .25, Musical instrument .23, Plucked string .18 |
| "Rain drummed on the roof…" (MC) | Music .34, Musical instrument .17, Synthesizer .13, Cacophony .12, Effects unit .05 |

Example real-clip tags (tiny q8_0): rooster → `Chicken, rooster` .91, `Fowl` .67,
`Crowing` .51; thunder → `Thunder` .69, `Thunderstorm` .63, `Rain` .61; guitar →
`Music` .78, `Guitar` .40, `Acoustic guitar` .34.

Controls confirm the model is working as intended: silence → `Silence` .52;
1 kHz sine → `Sine wave` .52, `Beep` .44; white noise → `White noise` .30. The
pure-tone control is the key contrast: a *single* tone is tagged as a tone, but
memdio's rapid multi-tone stream is tagged as `Music`/`Synthesizer` — an artefact
of the codec, not a property of the stored text.

### Latency comparison

| operation | median | notes |
| --- | --- | --- |
| memdio MultiChannel encode | 1.93 ms | 0.43 s tone clip |
| memdio MultiChannel decode | 3.17 ms | 0.43 s tone clip |
| memdio Binary encode / decode | 2.51 / 4.90 ms | 1.26 s tone clip |
| CED tiny (in-process, 4 threads) | 2.24 ms per 1.2 s clip | 532× realtime |
| CED tiny (in-process, 4 threads) | 11.43 ms per 6 s clip | 523× realtime |
| CED base (in-process, 4 threads) | 13.16 ms per 1.2 s clip | 91× realtime |
| CED base (in-process, 4 threads) | 71.70 ms per 6 s clip | 84× realtime |
| CED tiny / base (CLI wall, incl. load) | 37 / 59 ms per memdio clip | process + 6/88 MB model load, this run |
| spectral baseline | 2.06 ms per clip | numpy FFT features |

CED is fast enough for production (tens of ms per clip). Latency is **not** the
blocker; the absence of a meaningful signal is.

### Limitations

- Only three real clips and six synthetic texts: this is a falsification probe,
  not a statistically powered AudioSet benchmark. CED's own upstream mAP is
  reported on AudioSet (48.1–50.0 mAP for tiny→base), and we do not re-measure it.
- Target-hit@5 is a coarse keyword metric; the one base-model hit (`Vehicle`
  rank 2 on the traffic text) is treated as chance, which is why hit@1 and
  Jaccard are also reported.
- Pairwise cosine of the 527 scores is **not** discriminative here (real clips
  also average ~0.92 because dense low scores share a common bias). Top-5
  Jaccard is the meaningful content-discrimination number; it is 0.000 between
  real clips and ~0.5 within memdio clips.
- Wall times include CLI process startup and model load per invocation. The
  in-process numbers above come from `ced-cli bench` and represent steady state.
- No GPU/Metal backend was built; CPU results only. Upstream reports higher
  throughput with Metal/CUDA.
- memdio clips were generated with the default constructors (48 kHz, 20 ms
  slots); other codec settings would change the tone pattern but not the
  structural conclusion.

## 6. Recommendation

1. **Do not integrate CED into memdio's text-memory path.** It cannot recover
   memory content from tone audio; its tags would add storage, a model
   dependency (6–88 MB) and latency for zero retrieval value, and could actively
   mislead (`Music` tags on arbitrary text).
2. Keep this experiment as evidence and as a ready harness if memdio later adds
   **real audio ingestion** (voice notes, attachments). In that scenario CED is
   a strong candidate: accurate on real clips, MIT/Apache-2.0, 6 MB tiny model,
   CPU-only, ~11 ms per 6 s clip. A follow-up should benchmark tag-based
   retrieval (recall@k for audio queries) against the existing text-embedding
   baseline, which this probe does not cover.
3. If a cheap acoustic sanity check of the codec is ever wanted, the spectral
   baseline (RMS/centroid/flatness, ~2 ms) already separates tonal memdio
   blobs from broadband noise and needs no model; CED is unnecessary for that.

## 7. Reproduce

```sh
# 1. Build ced.cpp (outside the repo)
git clone --recursive https://github.com/localai-org/ced.cpp /tmp/cederp
cmake -S /tmp/cederp -B /tmp/cederp/build -DCED_BUILD_CLI=ON -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/cederp/build -j

# 2. Fetch two GGUF models (6 MB + 88 MB)
mkdir -p /tmp/ced-models
curl -L -o /tmp/ced-models/ced-tiny-q8_0.gguf \
  https://huggingface.co/mudler/ced-gguf/resolve/main/ced-tiny-q8_0.gguf
curl -L -o /tmp/ced-models/ced-base-q8_0.gguf \
  https://huggingface.co/mudler/ced-gguf/resolve/main/ced-base-q8_0.gguf

# 3. Run the probe (writes ced_eval_results.{json,md})
python experiments/ced_audio_tagging/ced_tagging_probe.py \
  --ced-cli /tmp/cederp/build/examples/cli/ced-cli \
  --ced-cpp-dir /tmp/cederp \
  --model tiny=/tmp/ced-models/ced-tiny-q8_0.gguf \
  --model base=/tmp/ced-models/ced-base-q8_0.gguf \
  --clips-dir /tmp/cederp/benchmarks/demo/clips \
  --out-dir experiments/ced_audio_tagging \
  --work-dir /tmp/ced-eval-audio

# 4. Helper unit tests
python -m pytest tests/test_ced_tagging_probe.py -q
```

The generated WAVs and models are **not** committed; only the script, README and
raw result files are.
