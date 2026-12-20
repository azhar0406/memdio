"""Probe native vs fallback ecc_decode parity (C16 D3-ECC)."""
import hashlib
import random
import sys

sys.path.insert(0, "/home/node/work/memdio")
import memdio_rs_native as native  # noqa: E402
import memdio_rs as py  # noqa: E402


def probe(fn, data):
    try:
        r = fn(bytes(data))
        return ("ok", hashlib.sha256(r).hexdigest()[:16], len(r))
    except Exception as e:  # noqa: BLE001
        return ("err", type(e).__name__, str(e)[:60])


LENGTHS = [0, 1, 31, 32, 33, 222, 223, 224, 254, 255, 256, 287, 446, 447, 500]
print("== PLAIN (intact ecc_encode output, by original msg length) ==")
for L in LENGTHS:
    msg = bytes((i * 7 + 3) % 256 for i in range(L))
    enc = native.ecc_encode(msg)
    n = probe(native.ecc_decode, enc)
    p = probe(py.ecc_decode, enc)
    match = "MATCH" if n == p else "DIVERGE"
    print(f"len={L:4d} enc={len(enc):4d} native={n} py={p} {match}")

print()
print("== RAW short input (<=32 bytes) straight to ecc_decode ==")
for L in [0, 1, 16, 31, 32]:
    raw = bytes((i * 5) % 256 for i in range(L)) if False else bytes((i * 5) % 256 for i in range(L))
    print(f"raw len={L:3d} native={probe(native.ecc_decode, raw)}")

print()
print("== CORRUPT on 223-byte msg (one 255-byte block) ==")
msg = bytes((i * 7 + 3) % 256 for i in range(223)) if False else bytes((i * 7 + 3) % 256 for i in range(223))
enc = bytearray(native.ecc_encode(msg))


def flip(buf, positions):
    b = bytearray(buf)
    for p in positions:
        b[p] ^= 0xA5
    return bytes(b)


cases = {
    "1 data byte": [5],
    "1 parity byte": [223 + 3],
    "10 parity bytes": [223 + i for i in range(10)],
    "16 mixed": [3, 40, 60, 100, 130, 160, 190, 210, 223 + 1, 223 + 5, 223 + 9,
                 223 + 13, 223 + 17, 223 + 21, 223 + 25, 223 + 29],
    "17 errors": list(range(16)) + [230],
    "40 errors": list(range(40)),
}
for name, pos in cases.items():
    d = flip(enc, pos)
    print(f"{name:14s} native={probe(native.ecc_decode, d)} py={probe(py.ecc_decode, d)}")

print()
print("== PARTIAL BLOCK corrupt: 100-byte msg -> 132-byte block ==")
msg = bytes((i * 11 + 1) % 256 for i in range(100))
enc = bytearray(native.ecc_encode(msg))
intact = native.ecc_decode(bytes(enc))
for name, pos in {
    "1 data byte": [7],
    "1 parity byte": [100 + 3],
    "16 errors": list(range(16)),
    "20 errors": list(range(20)),
}.items():
    d = flip(enc, pos)
    n = probe(native.ecc_decode, d)
    p = probe(py.ecc_decode, d)
    ok_prefix = n[0] == "ok" and hashlib.sha256(intact).hexdigest()[:16] == n[1]
    print(f"{name:14s} native={n} py={p} native_restores_intact={ok_prefix}")

print()
print("== FULL-FRAME encode/decode roundtrip parity ==")
for L in [0, 1, 31, 32, 223, 224, 255, 446, 500]:
    text = "x" * (L % 97 + 1) + "é" * (L % 13)
    try:
        sig_n = native.encode(text)
        sig_p = py.encode(text)
        sig_ok = sig_n == sig_p
    except Exception as e:  # noqa: BLE001
        print(f"textlen={L:4d} encode-err {e}")
        continue
    dn = native.decode(sig_n)
    dp = py.decode(sig_n)
    dp2 = py.decode(sig_p)
    print(f"textlen={L:4d} sig_match={sig_ok} native.decode={dn==text} py.decode(native_sig)={dp==text} py.decode(py_sig)={dp2==text}")

print()
print("== decode() with corrupted full-frame signal parity (CRC-passing payload) ==")
# Corrupt payload bytes post-ECC, re-header CRC to force ecc failure path, compare decode()
import struct
for L in [300, 446]:
    text = "y" * L
    enc = bytearray(native.ecc_encode(native.zlib_compress(text.encode())))
    enc[10] ^= 0xFF   # single data byte error -> correctable
    header = struct.pack("<4sBII", b"MEM3", 2, len(enc), native.crc32(bytes(enc)))
    frame = header + bytes(enc)
    dn = native.decode(list(native._bytes_to_signal(frame)) if hasattr(native, "_bytes_to_signal") else [])
    # simpler: call via encode path only; skip signal-level here
print("done")
