"""Frame-level decode() fallback + randomized fuzz for C16 D3-ECC fix."""
import random
import struct
import sys

sys.path.insert(0, "/home/node/work/memdio")
import memdio_rs_native as native  # noqa: E402
import memdio_rs as py  # noqa: E402


def frame(payload: bytes) -> bytes:
    return struct.pack("<4sBII", b"MEM3", 2, len(payload), native.crc32(payload)) + payload


def cmp_decode(frame_bytes: bytes) -> tuple:
    sig = py._encode_bytes(frame_bytes)  # identical on both sides (signal parity proven)
    dn = native.decode(sig)
    dp = py.decode(sig)
    return dn, dp, dn == dp


print("== FRAME-LEVEL decode() parity (CRC-valid corrupted ECC payloads) ==")
text = "the quick brown fox jumps over the lazy dog" * 9  # 405 bytes -> multi-block
compressed = native.zlib_compress(text.encode("utf-8"))
enc = bytearray(native.ecc_encode(compressed))
cases = {
    "intact": [],
    "1 data byte": [10],
    "16 errors (mixed)": [5, 60, 120, 180, 240, 300, 310, 320, 330, 223 + 1, 223 + 9,
                         223 + 17, 223 + 25, 446 + 3, 446 + 33, 446 + 63],
    "17 errors": list(range(17)),
    "40 errors": list(range(40)),
    "trailing partial 20 err": list(range(len(enc) - 100, len(enc) - 80)),
    "trailing partial 1 err": [len(enc) - 50],
}
for name, pos in cases.items():
    b = bytearray(enc)
    pos = [p % len(enc) for p in pos]
    for p in pos:
        b[p] ^= 0xA5
    dn, dp, ok = cmp_decode(frame(bytes(b)))
    print(f"{name:24s} native={dn!r:12.12s} py={dp!r:12.12s} PARITY={'OK' if ok else 'FAIL'}")

print()
print("== RANDOMIZED FUZZ: native.ecc_decode vs memdio_rs.ecc_decode ==")
rng = random.Random(1337)
fails = 0
total = 0
for trial in range(400):
    L = rng.choice([0, 1, 31, 32, 33, 60, 100, 222, 223, 224, 254, 255, 256, 286, 287, 288, 446, 447, 511, 512, 600, 1013])
    msg = bytes(rng.randrange(256) for _ in range(L))
    enc = bytearray(native.ecc_encode(msg))
    k = rng.choice([0, 0, 1, 2, 5, 8, 16, 17, 20])
    pos = rng.sample(range(len(enc)), min(k, len(enc))) if k else []
    for p in pos:
        enc[p] ^= 1 << rng.randrange(8)
    try:
        n = ("ok", native.ecc_decode(bytes(enc)))
    except Exception as e:  # noqa: BLE001
        n = ("err", type(e).__name__)
    try:
        p = ("ok", py.ecc_decode(bytes(enc)))
    except Exception as e:  # noqa: BLE001
        p = ("err", type(e).__name__)
    total += 1
    if n != p:
        fails += 1
        print(f"FAIL trial={trial} L={L} k={k} n={n[0]} p={p[0]}"
              + (f" bytes_eq={n[1]==p[1]}" if n[0]==p[0]=='ok' else ""))
print(f"FUZZ: {total - fails}/{total} identical")

print()
print("== FUZZ full-block correctable: 1..16 random errors restore original ==")
fails2 = 0
for trial in range(200):
    msg = bytes(rng.randrange(256) for _ in range(223))
    enc = bytearray(native.ecc_encode(msg))
    k = rng.randrange(1, 17)
    for p in rng.sample(range(255), k):
        enc[p] ^= 1 << rng.randrange(8)
    rn = native.ecc_decode(bytes(enc))
    rp = py.ecc_decode(bytes(enc))
    if rn != msg or rp != msg or rn != rp:
        fails2 += 1
        print(f"FAIL trial={trial} k={k}")
print(f"CORRECTABLE: {200 - fails2}/200 restored identically on both sides")
