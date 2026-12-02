# CED acoustic-tagging evaluation — raw results

Generated: 2026-12-02T12:21:35Z  |  threads: 4

- `ced_text_dog_mc` (memdio, 0.44s) text='The dog barked loudly by the river at sunset.'
- `ced_text_dog_binary` (memdio, 1.3s) text='The dog barked loudly by the river at sunset.'
- `ced_text_guitar_mc` (memdio, 0.4s) text='She played a jazz guitar solo on stage.'
- `ced_text_guitar_binary` (memdio, 1.2s) text='She played a jazz guitar solo on stage.'
- `ced_text_thunder_mc` (memdio, 0.46s) text='A thunderstorm rolled over the city last night.'
- `ced_text_thunder_binary` (memdio, 1.34s) text='A thunderstorm rolled over the city last night.'
- `ced_text_baby_mc` (memdio, 0.42s) text='The baby cried until the ambulance arrived.'
- `ced_text_baby_binary` (memdio, 1.22s) text='The baby cried until the ambulance arrived.'
- `ced_text_traffic_mc` (memdio, 0.44s) text='Heavy city traffic blocked the intersection.'
- `ced_text_traffic_binary` (memdio, 1.3s) text='Heavy city traffic blocked the intersection.'
- `ced_text_rain_mc` (memdio, 0.4s) text='Rain drummed on the roof all afternoon.'
- `ced_text_rain_binary` (memdio, 1.2s) text='Rain drummed on the roof all afternoon.'
- `ced_ctrl_silence` (control, 3.0s)
- `ced_ctrl_tone1k` (control, 3.0s)
- `ced_ctrl_noise` (control, 3.0s)
- `ced_real_guitar` (real, 6.0s)
- `ced_real_rooster` (real, 6.0s)
- `ced_real_thunder` (real, 6.0s)

## Model: tiny

| clip | group | top-5 tags | wall s |
|---|---|---|---|
| ced_text_dog_mc | memdio | Music 0.791, Musical instrument 0.541, Synthesizer 0.358, Cacophony 0.281, Guitar 0.199 | 0.056 |
| ced_text_dog_binary | memdio | Synthesizer 0.662, Music 0.465, Musical instrument 0.222, Keyboard (musical) 0.144, Sound effect 0.109 | 0.048 |
| ced_text_guitar_mc | memdio | Music 0.425, Cacophony 0.337, Musical instrument 0.238, Synthesizer 0.205, Effects unit 0.200 | 0.039 |
| ced_text_guitar_binary | memdio | Synthesizer 0.512, Music 0.417, Musical instrument 0.099, Sound effect 0.092, Keyboard (musical) 0.083 | 0.036 |
| ced_text_thunder_mc | memdio | Music 0.433, Effects unit 0.297, Distortion 0.251, Musical instrument 0.232, Plucked string instrument 0.178 | 0.065 |
| ced_text_thunder_binary | memdio | Synthesizer 0.560, Music 0.471, Musical instrument 0.179, Sound effect 0.113, Keyboard (musical) 0.105 | 0.031 |
| ced_text_baby_mc | memdio | Music 0.297, Cacophony 0.188, Musical instrument 0.155, Plucked string instrument 0.087, Sound effect 0.079 | 0.054 |
| ced_text_baby_binary | memdio | Synthesizer 0.628, Music 0.610, Musical instrument 0.289, Keyboard (musical) 0.178, Piano 0.097 | 0.080 |
| ced_text_traffic_mc | memdio | Music 0.326, Synthesizer 0.138, Musical instrument 0.096, Cacophony 0.094, Telephone 0.036 | 0.019 |
| ced_text_traffic_binary | memdio | Synthesizer 0.612, Music 0.403, Musical instrument 0.177, Sound effect 0.148, Keyboard (musical) 0.136 | 0.021 |
| ced_text_rain_mc | memdio | Music 0.342, Musical instrument 0.171, Synthesizer 0.130, Cacophony 0.118, Effects unit 0.045 | 0.018 |
| ced_text_rain_binary | memdio | Synthesizer 0.568, Music 0.521, Musical instrument 0.154, Keyboard (musical) 0.123, Sound effect 0.083 | 0.023 |
| ced_ctrl_silence | control | Silence 0.518, Music 0.133, Sound effect 0.037, Sine wave 0.026, Television 0.014 | 0.025 |
| ced_ctrl_tone1k | control | Sine wave 0.521, Beep, bleep 0.442, Dial tone 0.037, Sound effect 0.027, Busy signal 0.008 | 0.028 |
| ced_ctrl_noise | control | White noise 0.300, Static 0.097, Waterfall 0.095, Noise 0.072, Pink noise 0.065 | 0.026 |
| ced_real_guitar | real | Music 0.781, Guitar 0.397, Musical instrument 0.395, Acoustic guitar 0.341, Plucked string instrument 0.337 | 0.038 |
| ced_real_rooster | real | Chicken, rooster 0.914, Fowl 0.673, Crowing, cock-a-doodle-doo 0.505, Cluck 0.442, Livestock, farm animals, working animals 0.424 | 0.032 |
| ced_real_thunder | real | Thunder 0.687, Thunderstorm 0.627, Rain 0.615, Rain on surface 0.154, Raindrop 0.074 | 0.031 |

```json
{
  "memdio": {
    "n": 12,
    "target_hit_at_5_rate": 0.0,
    "target_hit_at_1_rate": 0.0,
    "unique_top1_labels": 2,
    "median_wall_s": 0.0374
  },
  "real": {
    "n": 3,
    "target_hit_at_5_rate": 1.0,
    "target_hit_at_1_rate": 0.667,
    "unique_top1_labels": 3,
    "median_wall_s": 0.0323
  },
  "control": {
    "n": 3,
    "labels": {
      "ced_ctrl_silence": [
        {
          "label": "Silence",
          "score": 0.518
        },
        {
          "label": "Music",
          "score": 0.1327
        },
        {
          "label": "Sound effect",
          "score": 0.0366
        }
      ],
      "ced_ctrl_tone1k": [
        {
          "label": "Sine wave",
          "score": 0.5215
        },
        {
          "label": "Beep, bleep",
          "score": 0.4417
        },
        {
          "label": "Dial tone",
          "score": 0.0371
        }
      ],
      "ced_ctrl_noise": [
        {
          "label": "White noise",
          "score": 0.3003
        },
        {
          "label": "Static",
          "score": 0.0969
        },
        {
          "label": "Waterfall",
          "score": 0.0947
        }
      ]
    }
  }
}
```

```json
{
  "memdio": {
    "mean_pairwise_cosine": 0.9632,
    "mean_top5_jaccard": 0.5355,
    "min_cosine": 0.8924,
    "max_cosine": 0.9975,
    "pairs": 66
  },
  "real": {
    "mean_pairwise_cosine": 0.9243,
    "mean_top5_jaccard": 0.0,
    "min_cosine": 0.8893,
    "max_cosine": 0.98,
    "pairs": 3
  }
}
```

## Model: base

| clip | group | top-5 tags | wall s |
|---|---|---|---|
| ced_text_dog_mc | memdio | Music 0.205, Cacophony 0.071, Synthesizer 0.059, Musical instrument 0.050, Speech 0.046 | 0.065 |
| ced_text_dog_binary | memdio | Synthesizer 0.513, Music 0.496, Musical instrument 0.152, Theremin 0.126, Keyboard (musical) 0.070 | 0.048 |
| ced_text_guitar_mc | memdio | Music 0.177, Synthesizer 0.077, Speech 0.067, Musical instrument 0.058, Vehicle 0.051 | 0.044 |
| ced_text_guitar_binary | memdio | Synthesizer 0.325, Music 0.316, Sound effect 0.087, Musical instrument 0.073, Electronic music 0.047 | 0.059 |
| ced_text_thunder_mc | memdio | Music 0.258, Cacophony 0.121, Musical instrument 0.097, Synthesizer 0.086, Vehicle 0.060 | 0.061 |
| ced_text_thunder_binary | memdio | Synthesizer 0.403, Music 0.400, Musical instrument 0.114, Sound effect 0.097, Theremin 0.064 | 0.078 |
| ced_text_baby_mc | memdio | Music 0.148, Vehicle 0.079, Synthesizer 0.063, Speech 0.053, Musical instrument 0.052 | 0.052 |
| ced_text_baby_binary | memdio | Music 0.517, Synthesizer 0.505, Musical instrument 0.149, Sound effect 0.087, Keyboard (musical) 0.075 | 0.070 |
| ced_text_traffic_mc | memdio | Music 0.124, Vehicle 0.069, Speech 0.050, Cacophony 0.047, Synthesizer 0.046 | 0.053 |
| ced_text_traffic_binary | memdio | Synthesizer 0.398, Music 0.372, Theremin 0.150, Musical instrument 0.106, Sound effect 0.091 | 0.058 |
| ced_text_rain_mc | memdio | Music 0.133, Vehicle 0.073, Speech 0.055, Synthesizer 0.053, Clatter 0.049 | 0.056 |
| ced_text_rain_binary | memdio | Music 0.469, Synthesizer 0.431, Musical instrument 0.121, Electronic music 0.066, Sound effect 0.065 | 0.071 |
| ced_ctrl_silence | control | Silence 0.507, Music 0.107, Sound effect 0.040, Speech 0.029, Television 0.017 | 0.079 |
| ced_ctrl_tone1k | control | Beep, bleep 0.532, Sine wave 0.427, Dial tone 0.033, Sound effect 0.028, Chirp tone 0.019 | 0.132 |
| ced_ctrl_noise | control | White noise 0.289, Static 0.160, Waterfall 0.091, Spray 0.057, Pink noise 0.044 | 0.076 |
| ced_real_guitar | real | Music 0.837, Guitar 0.524, Musical instrument 0.517, Plucked string instrument 0.468, Acoustic guitar 0.448 | 0.116 |
| ced_real_rooster | real | Chicken, rooster 0.917, Fowl 0.679, Crowing, cock-a-doodle-doo 0.589, Cluck 0.468, Bird 0.365 | 0.119 |
| ced_real_thunder | real | Thunderstorm 0.893, Thunder 0.874, Rain 0.768, Rain on surface 0.221, Raindrop 0.185 | 0.131 |

```json
{
  "memdio": {
    "n": 12,
    "target_hit_at_5_rate": 0.083,
    "target_hit_at_1_rate": 0.0,
    "unique_top1_labels": 2,
    "median_wall_s": 0.0586
  },
  "real": {
    "n": 3,
    "target_hit_at_5_rate": 1.0,
    "target_hit_at_1_rate": 0.667,
    "unique_top1_labels": 3,
    "median_wall_s": 0.1187
  },
  "control": {
    "n": 3,
    "labels": {
      "ced_ctrl_silence": [
        {
          "label": "Silence",
          "score": 0.5066
        },
        {
          "label": "Music",
          "score": 0.1072
        },
        {
          "label": "Sound effect",
          "score": 0.0403
        }
      ],
      "ced_ctrl_tone1k": [
        {
          "label": "Beep, bleep",
          "score": 0.5316
        },
        {
          "label": "Sine wave",
          "score": 0.4269
        },
        {
          "label": "Dial tone",
          "score": 0.0333
        }
      ],
      "ced_ctrl_noise": [
        {
          "label": "White noise",
          "score": 0.2889
        },
        {
          "label": "Static",
          "score": 0.1604
        },
        {
          "label": "Waterfall",
          "score": 0.0911
        }
      ]
    }
  }
}
```

```json
{
  "memdio": {
    "mean_pairwise_cosine": 0.9387,
    "mean_top5_jaccard": 0.5051,
    "min_cosine": 0.8618,
    "max_cosine": 0.9994,
    "pairs": 66
  },
  "real": {
    "mean_pairwise_cosine": 0.9432,
    "mean_top5_jaccard": 0.0,
    "min_cosine": 0.9037,
    "max_cosine": 0.9834,
    "pairs": 3
  }
}
```
