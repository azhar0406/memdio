//! Rust byte parity test against the generated golden vectors.
//!
//! Phase 5 parity testing verifies per-surface exact assertions (ruling B
//! v1797096405) against `parity_goldens.rs` / `signals.bin`:
//! - S1: MEM3 header bytes (with CRC32)
//! - S2: zlib stream (level 6)
//! - S4: RS(255,223) blocks
//! - S5: MC3M frames/slots
//! - S6: encode-side signal (sin + Hann + normalization)
//! - S8: full MEM3 framed blob
//!
//! All surfaces use exact `==` equality; there is no tolerance predicate.
//!
//! The vector tables are built at runtime (`OnceLock`), never in `const`
//! context. Payload bytes for MEM3 vectors are recovered from the committed
//! golden zlib streams, so the test never needs a Rust RNG reimplementation.

// Generated test names intentionally mirror the uppercase golden scenario IDs.
#![allow(non_snake_case)]

include!("parity_goldens.rs");

use memdio_rs_native::{
    crc32, decode_bytes_with_header, encode_bytes, mc3m_bytes_to_slots, mc3m_encode,
    mem3_encode_bytes, zlib_compress, zlib_decompress, ReedSolomonECC, HEADER_MAGIC, HEADER_SIZE,
    HEADER_VERSION,
};
use std::sync::OnceLock;

// ============================================================================
// Runtime vector tables
// ============================================================================
#[derive(Debug)]
struct TestVector {
    id: &'static str,
    payload: Vec<u8>,
    #[allow(dead_code)] // Retained as human-readable metadata for each golden vector.
    description: &'static str,
    header: &'static [u8],
    rs: &'static [u8],
    zlib: &'static [u8],
    framed: &'static [u8],
}

impl TestVector {
    fn new(
        id: &'static str,
        description: &'static str,
        header: &'static [u8],
        rs: &'static [u8],
        zlib: &'static [u8],
        framed: &'static [u8],
    ) -> Self {
        let payload = zlib_decompress(zlib)
            .unwrap_or_else(|error| panic!("{id}: golden zlib does not decompress: {error}"));
        Self {
            id,
            payload,
            description,
            header,
            rs,
            zlib,
            framed,
        }
    }
}

fn mem3_vectors() -> &'static Vec<TestVector> {
    static VECTORS: OnceLock<Vec<TestVector>> = OnceLock::new();
    VECTORS.get_or_init(|| {
        vec![
            TestVector::new(
                "C0_EMPTY",
                "empty payload",
                GOLDEN_HEADER_C0_EMPTY,
                GOLDEN_RS_C0_EMPTY,
                GOLDEN_ZLIB_C0_EMPTY,
                GOLDEN_FRAMED_C0_EMPTY,
            ),
            TestVector::new(
                "C1_A",
                "single char 'A'",
                GOLDEN_HEADER_C1_A,
                GOLDEN_RS_C1_A,
                GOLDEN_ZLIB_C1_A,
                GOLDEN_FRAMED_C1_A,
            ),
            TestVector::new(
                "C1_B00",
                "byte 0x00",
                GOLDEN_HEADER_C1_B00,
                GOLDEN_RS_C1_B00,
                GOLDEN_ZLIB_C1_B00,
                GOLDEN_FRAMED_C1_B00,
            ),
            TestVector::new(
                "C1_BFF",
                "byte 0xFF",
                GOLDEN_HEADER_C1_BFF,
                GOLDEN_RS_C1_BFF,
                GOLDEN_ZLIB_C1_BFF,
                GOLDEN_FRAMED_C1_BFF,
            ),
            TestVector::new(
                "C2_B222",
                "222 bytes",
                GOLDEN_HEADER_C2_B222,
                GOLDEN_RS_C2_B222,
                GOLDEN_ZLIB_C2_B222,
                GOLDEN_FRAMED_C2_B222,
            ),
            TestVector::new(
                "C2_B223",
                "223 bytes",
                GOLDEN_HEADER_C2_B223,
                GOLDEN_RS_C2_B223,
                GOLDEN_ZLIB_C2_B223,
                GOLDEN_FRAMED_C2_B223,
            ),
            TestVector::new(
                "C2_B224",
                "224 bytes",
                GOLDEN_HEADER_C2_B224,
                GOLDEN_RS_C2_B224,
                GOLDEN_ZLIB_C2_B224,
                GOLDEN_FRAMED_C2_B224,
            ),
            TestVector::new(
                "C2_B255",
                "255 bytes",
                GOLDEN_HEADER_C2_B255,
                GOLDEN_RS_C2_B255,
                GOLDEN_ZLIB_C2_B255,
                GOLDEN_FRAMED_C2_B255,
            ),
            TestVector::new(
                "C2_B446",
                "446 bytes",
                GOLDEN_HEADER_C2_B446,
                GOLDEN_RS_C2_B446,
                GOLDEN_ZLIB_C2_B446,
                GOLDEN_FRAMED_C2_B446,
            ),
            TestVector::new(
                "C2_B669",
                "669 bytes",
                GOLDEN_HEADER_C2_B669,
                GOLDEN_RS_C2_B669,
                GOLDEN_ZLIB_C2_B669,
                GOLDEN_FRAMED_C2_B669,
            ),
            TestVector::new(
                "C3_RAND64",
                "64-byte random",
                GOLDEN_HEADER_C3_RAND64,
                GOLDEN_RS_C3_RAND64,
                GOLDEN_ZLIB_C3_RAND64,
                GOLDEN_FRAMED_C3_RAND64,
            ),
            TestVector::new(
                "C3_RAND4096",
                "4096-byte random",
                GOLDEN_HEADER_C3_RAND4096,
                GOLDEN_RS_C3_RAND4096,
                GOLDEN_ZLIB_C3_RAND4096,
                GOLDEN_FRAMED_C3_RAND4096,
            ),
            TestVector::new(
                "C4_ZERO_RUN",
                "1024 zeros",
                GOLDEN_HEADER_C4_ZERO_RUN,
                GOLDEN_RS_C4_ZERO_RUN,
                GOLDEN_ZLIB_C4_ZERO_RUN,
                GOLDEN_FRAMED_C4_ZERO_RUN,
            ),
            TestVector::new(
                "C4_FF_RUN",
                "1024 0xFF",
                GOLDEN_HEADER_C4_FF_RUN,
                GOLDEN_RS_C4_FF_RUN,
                GOLDEN_ZLIB_C4_FF_RUN,
                GOLDEN_FRAMED_C4_FF_RUN,
            ),
            TestVector::new(
                "C4_ALTERNATING",
                "alternating 00/FF",
                GOLDEN_HEADER_C4_ALTERNATING,
                GOLDEN_RS_C4_ALTERNATING,
                GOLDEN_ZLIB_C4_ALTERNATING,
                GOLDEN_FRAMED_C4_ALTERNATING,
            ),
            TestVector::new(
                "C4_ALLBYTE_X8",
                "all bytes x8",
                GOLDEN_HEADER_C4_ALLBYTE_X8,
                GOLDEN_RS_C4_ALLBYTE_X8,
                GOLDEN_ZLIB_C4_ALLBYTE_X8,
                GOLDEN_FRAMED_C4_ALLBYTE_X8,
            ),
            TestVector::new(
                "C4_TWO_BLOCKS",
                "2 RS blocks",
                GOLDEN_HEADER_C4_TWO_BLOCKS,
                GOLDEN_RS_C4_TWO_BLOCKS,
                GOLDEN_ZLIB_C4_TWO_BLOCKS,
                GOLDEN_FRAMED_C4_TWO_BLOCKS,
            ),
            TestVector::new(
                "C4_FOUR_BLOCKS",
                "4 RS blocks",
                GOLDEN_HEADER_C4_FOUR_BLOCKS,
                GOLDEN_RS_C4_FOUR_BLOCKS,
                GOLDEN_ZLIB_C4_FOUR_BLOCKS,
                GOLDEN_FRAMED_C4_FOUR_BLOCKS,
            ),
            TestVector::new(
                "C5_MEMOIRE",
                "French accented",
                GOLDEN_HEADER_C5_MEMOIRE,
                GOLDEN_RS_C5_MEMOIRE,
                GOLDEN_ZLIB_C5_MEMOIRE,
                GOLDEN_FRAMED_C5_MEMOIRE,
            ),
            TestVector::new(
                "C5_CJK",
                "Japanese",
                GOLDEN_HEADER_C5_CJK,
                GOLDEN_RS_C5_CJK,
                GOLDEN_ZLIB_C5_CJK,
                GOLDEN_FRAMED_C5_CJK,
            ),
            TestVector::new(
                "C5_EMOJI",
                "emoji",
                GOLDEN_HEADER_C5_EMOJI,
                GOLDEN_RS_C5_EMOJI,
                GOLDEN_ZLIB_C5_EMOJI,
                GOLDEN_FRAMED_C5_EMOJI,
            ),
            TestVector::new(
                "C5_COMBINING",
                "combining accent",
                GOLDEN_HEADER_C5_COMBINING,
                GOLDEN_RS_C5_COMBINING,
                GOLDEN_ZLIB_C5_COMBINING,
                GOLDEN_FRAMED_C5_COMBINING,
            ),
            TestVector::new(
                "C5_RTL",
                "Arabic RTL",
                GOLDEN_HEADER_C5_RTL,
                GOLDEN_RS_C5_RTL,
                GOLDEN_ZLIB_C5_RTL,
                GOLDEN_FRAMED_C5_RTL,
            ),
            TestVector::new(
                "C5_EMBEDDED_NUL",
                "embedded NUL",
                GOLDEN_HEADER_C5_EMBEDDED_NUL,
                GOLDEN_RS_C5_EMBEDDED_NUL,
                GOLDEN_ZLIB_C5_EMBEDDED_NUL,
                GOLDEN_FRAMED_C5_EMBEDDED_NUL,
            ),
            TestVector::new(
                "C5_U1F3B6",
                "musical symbol",
                GOLDEN_HEADER_C5_U1F3B6,
                GOLDEN_RS_C5_U1F3B6,
                GOLDEN_ZLIB_C5_U1F3B6,
                GOLDEN_FRAMED_C5_U1F3B6,
            ),
            TestVector::new(
                "C6_1MIB",
                "1 MiB payload",
                GOLDEN_HEADER_C6_1MIB,
                GOLDEN_RS_C6_1MIB,
                GOLDEN_ZLIB_C6_1MIB,
                GOLDEN_FRAMED_C6_1MIB,
            ),
        ]
    })
}

struct Mc3mVector {
    id: &'static str,
    text: String,
    framed: &'static [u8],
    slots: &'static [u8],
}

impl Mc3mVector {
    fn new(
        id: &'static str,
        text: impl Into<String>,
        framed: &'static [u8],
        slots: &'static [u8],
    ) -> Self {
        Self {
            id,
            text: text.into(),
            framed,
            slots,
        }
    }
}

fn mc3m_vectors() -> &'static Vec<Mc3mVector> {
    static VECTORS: OnceLock<Vec<Mc3mVector>> = OnceLock::new();
    VECTORS.get_or_init(|| {
        vec![
            Mc3mVector::new(
                "C0_EMPTY",
                "",
                GOLDEN_MC3M_FRAMED_C0_EMPTY,
                GOLDEN_MC3M_SLOTS_C0_EMPTY,
            ),
            Mc3mVector::new("C1_A", "A", GOLDEN_MC3M_FRAMED_C1_A, GOLDEN_MC3M_SLOTS_C1_A),
            Mc3mVector::new(
                "C2_MC3M_EMPTY",
                "",
                GOLDEN_MC3M_FRAMED_C2_MC3M_EMPTY,
                GOLDEN_MC3M_SLOTS_C2_MC3M_EMPTY,
            ),
            Mc3mVector::new(
                "C2_MC3M_A",
                "A",
                GOLDEN_MC3M_FRAMED_C2_MC3M_A,
                GOLDEN_MC3M_SLOTS_C2_MC3M_A,
            ),
            Mc3mVector::new(
                "C2_MC3M_AB",
                "AB",
                GOLDEN_MC3M_FRAMED_C2_MC3M_AB,
                GOLDEN_MC3M_SLOTS_C2_MC3M_AB,
            ),
            Mc3mVector::new(
                "C2_MC3M_ABC",
                "ABC",
                GOLDEN_MC3M_FRAMED_C2_MC3M_ABC,
                GOLDEN_MC3M_SLOTS_C2_MC3M_ABC,
            ),
            Mc3mVector::new(
                "C2_MC3M_ABCABC",
                "abcabc",
                GOLDEN_MC3M_FRAMED_C2_MC3M_ABCABC,
                GOLDEN_MC3M_SLOTS_C2_MC3M_ABCABC,
            ),
            Mc3mVector::new(
                "C2_MC3M_X60",
                "x".repeat(60),
                GOLDEN_MC3M_FRAMED_C2_MC3M_X60,
                GOLDEN_MC3M_SLOTS_C2_MC3M_X60,
            ),
            Mc3mVector::new(
                "C2_MC3M_Y63",
                "y".repeat(63),
                GOLDEN_MC3M_FRAMED_C2_MC3M_Y63,
                GOLDEN_MC3M_SLOTS_C2_MC3M_Y63,
            ),
            Mc3mVector::new(
                "C5_MEMOIRE",
                "mémoire",
                GOLDEN_MC3M_FRAMED_C5_MEMOIRE,
                GOLDEN_MC3M_SLOTS_C5_MEMOIRE,
            ),
            Mc3mVector::new(
                "C5_CJK",
                "日本語",
                GOLDEN_MC3M_FRAMED_C5_CJK,
                GOLDEN_MC3M_SLOTS_C5_CJK,
            ),
            Mc3mVector::new(
                "C5_EMOJI",
                "😀",
                GOLDEN_MC3M_FRAMED_C5_EMOJI,
                GOLDEN_MC3M_SLOTS_C5_EMOJI,
            ),
            Mc3mVector::new(
                "C5_COMBINING",
                "e\u{0301}",
                GOLDEN_MC3M_FRAMED_C5_COMBINING,
                GOLDEN_MC3M_SLOTS_C5_COMBINING,
            ),
            Mc3mVector::new(
                "C5_RTL",
                "مرحبا",
                GOLDEN_MC3M_FRAMED_C5_RTL,
                GOLDEN_MC3M_SLOTS_C5_RTL,
            ),
            Mc3mVector::new(
                "C5_EMBEDDED_NUL",
                "a\0b",
                GOLDEN_MC3M_FRAMED_C5_EMBEDDED_NUL,
                GOLDEN_MC3M_SLOTS_C5_EMBEDDED_NUL,
            ),
            Mc3mVector::new(
                "C5_U1F3B6",
                "𝄞",
                GOLDEN_MC3M_FRAMED_C5_U1F3B6,
                GOLDEN_MC3M_SLOTS_C5_U1F3B6,
            ),
        ]
    })
}

fn vector_by_id(id: &str) -> &'static TestVector {
    mem3_vectors()
        .iter()
        .find(|vector| vector.id == id)
        .unwrap_or_else(|| panic!("unknown MEM3 vector id {id}"))
}

fn check_header(id: &str) {
    let vector = vector_by_id(id);
    let encoded = mem3_encode_bytes(&vector.payload);
    assert_eq!(&encoded[..HEADER_SIZE], vector.header, "{}: header", id);
    assert_eq!(encoded, vector.framed, "{}: full MEM3 frame", id);
}

fn check_framed(id: &str) {
    let vector = vector_by_id(id);
    assert_eq!(
        mem3_encode_bytes(&vector.payload),
        vector.framed,
        "{}: full MEM3 frame",
        id
    );
}

fn flat_slots(golden: &[u8]) -> Vec<[u8; 4]> {
    // Stable equivalent of `golden.as_chunks::<4>().0`: ignore any trailing
    // remainder and copy each complete 4-byte slot.
    golden
        .chunks_exact(4)
        .map(|chunk| [chunk[0], chunk[1], chunk[2], chunk[3]])
        .collect()
}

// ============================================================================
// S1: MEM3 header bytes
// ============================================================================
#[test]
fn s1_headers_match_goldens_for_all_vectors() {
    for vector in mem3_vectors() {
        check_header(vector.id);
    }
}

// task-required direct assertions for C0 / C1_A
#[test]
fn s1_header_empty_bytes_match_golden() {
    let encoded = mem3_encode_bytes(b"");
    assert_eq!(&encoded[..HEADER_SIZE], GOLDEN_HEADER_C0_EMPTY);
}

#[test]
fn s1_header_1b_matches_golden_c1_a() {
    let encoded = mem3_encode_bytes(b"A");
    assert_eq!(&encoded[..HEADER_SIZE], GOLDEN_HEADER_C1_A);
}

macro_rules! s1_tests {
    ($($fname:ident => $id:literal),* $(,)?) => {
        $(#[test] fn $fname() { check_header($id); })*
    };
}

s1_tests!(
    s1_header_C0_EMPTY => "C0_EMPTY",
    s1_header_C1_A => "C1_A",
    s1_header_C1_B00 => "C1_B00",
    s1_header_C1_BFF => "C1_BFF",
    s1_header_C2_B222 => "C2_B222",
    s1_header_C2_B223 => "C2_B223",
    s1_header_C2_B224 => "C2_B224",
    s1_header_C2_B255 => "C2_B255",
    s1_header_C2_B446 => "C2_B446",
    s1_header_C2_B669 => "C2_B669",
    s1_header_C3_RAND64 => "C3_RAND64",
    s1_header_C3_RAND4096 => "C3_RAND4096",
    s1_header_C4_ZERO_RUN => "C4_ZERO_RUN",
    s1_header_C4_FF_RUN => "C4_FF_RUN",
    s1_header_C4_ALTERNATING => "C4_ALTERNATING",
    s1_header_C4_ALLBYTE_X8 => "C4_ALLBYTE_X8",
    s1_header_C4_TWO_BLOCKS => "C4_TWO_BLOCKS",
    s1_header_C4_FOUR_BLOCKS => "C4_FOUR_BLOCKS",
    s1_header_C5_MEMOIRE => "C5_MEMOIRE",
    s1_header_C5_CJK => "C5_CJK",
    s1_header_C5_EMOJI => "C5_EMOJI",
    s1_header_C5_COMBINING => "C5_COMBINING",
    s1_header_C5_RTL => "C5_RTL",
    s1_header_C5_EMBEDDED_NUL => "C5_EMBEDDED_NUL",
    s1_header_C5_U1F3B6 => "C5_U1F3B6",
    s1_header_C6_1MIB => "C6_1MIB",
);

// ============================================================================
// S2: zlib stream (level 6)
// ============================================================================
#[test]
fn s2_zlib_streams_match_goldens() {
    for vector in mem3_vectors() {
        let compressed = zlib_compress(&vector.payload).unwrap();
        assert_eq!(&compressed, vector.zlib, "{}: zlib", vector.id);
        assert_eq!(
            zlib_decompress(vector.zlib).unwrap(),
            vector.payload,
            "{}: zlib roundtrip",
            vector.id
        );
    }
}

// ============================================================================
// S4: RS(255,223) encoding
// ============================================================================
#[test]
fn s4_rs_encoding_matches_goldens_for_zlib_outputs() {
    let ecc = ReedSolomonECC::new();
    for vector in mem3_vectors() {
        let encoded = ecc.encode(vector.zlib).unwrap();
        assert_eq!(&encoded, vector.rs, "{}: RS", vector.id);
    }
}

// ============================================================================
// S5: MC3M frames and slots
// ============================================================================
#[test]
fn s5_mc3m_framed_match_goldens() {
    for vector in mc3m_vectors() {
        let framed = mc3m_encode(&vector.text).unwrap();
        assert_eq!(&framed, vector.framed, "{}: MC3M frame", vector.id);
    }
}

#[test]
fn s5_mc3m_framed_c0_matches_golden() {
    assert_eq!(mc3m_encode("").unwrap(), GOLDEN_MC3M_FRAMED_C0_EMPTY);
}

#[test]
fn s5_mc3m_slots_match_goldens() {
    for vector in mc3m_vectors() {
        let framed = mc3m_encode(&vector.text).unwrap();
        let slots = mc3m_bytes_to_slots(&framed);
        assert_eq!(slots, flat_slots(vector.slots), "{}: MC3M slots", vector.id);
    }
}

#[test]
fn s5_slots_empty_matches_golden() {
    let framed = mc3m_encode("").unwrap();
    let slots = mc3m_bytes_to_slots(&framed);
    assert_eq!(slots, flat_slots(GOLDEN_MC3M_SLOTS_C0_EMPTY));
}

// ============================================================================
// S6: encode-side signal (SIGNALS_BIN sidecar)
// ============================================================================
fn signal_bytes(offset: usize, len: usize) -> &'static [u8] {
    &SIGNALS_BIN[offset..offset + len]
}

fn assert_signal_matches(framed: &[u8], offset: usize, len: usize, samples: usize) {
    let expected = signal_bytes(offset, len);
    let signal = encode_bytes(framed);
    assert_eq!(signal.len(), samples, "signal sample count");
    let mut actual = Vec::with_capacity(signal.len() * 8);
    for sample in signal {
        actual.extend_from_slice(&sample.to_le_bytes());
    }
    assert_eq!(
        actual.as_slice(),
        expected,
        "signal bytes differ from sidecar"
    );
}

#[test]
fn s6_signal_c1_b00_matches_golden_full_comparison() {
    assert_signal_matches(
        GOLDEN_FRAMED_C1_B00,
        GOLDEN_SIGNAL_C1_B00_OFFSET,
        GOLDEN_SIGNAL_C1_B00_LEN,
        GOLDEN_SIGNAL_C1_B00_SAMPLES,
    );
}

#[test]
fn s6_signal_c1_bff_matches_golden_full_comparison() {
    assert_signal_matches(
        GOLDEN_FRAMED_C1_BFF,
        GOLDEN_SIGNAL_C1_BFF_OFFSET,
        GOLDEN_SIGNAL_C1_BFF_LEN,
        GOLDEN_SIGNAL_C1_BFF_SAMPLES,
    );
}

// ============================================================================
// S8: full MEM3 framed output
// ============================================================================
#[test]
fn s8_framed_outputs_match_goldens() {
    for vector in mem3_vectors() {
        check_framed(vector.id);
    }
}

macro_rules! s8_tests {
    ($($fname:ident => $id:literal),* $(,)?) => {
        $(#[test] fn $fname() { check_framed($id); })*
    };
}

s8_tests!(
    s8_framed_C0_EMPTY => "C0_EMPTY",
    s8_framed_C1_A => "C1_A",
    s8_framed_C1_B00 => "C1_B00",
    s8_framed_C1_BFF => "C1_BFF",
    s8_framed_C2_B222 => "C2_B222",
    s8_framed_C2_B223 => "C2_B223",
    s8_framed_C2_B224 => "C2_B224",
    s8_framed_C2_B255 => "C2_B255",
    s8_framed_C2_B446 => "C2_B446",
    s8_framed_C2_B669 => "C2_B669",
    s8_framed_C3_RAND64 => "C3_RAND64",
    s8_framed_C3_RAND4096 => "C3_RAND4096",
    s8_framed_C4_ZERO_RUN => "C4_ZERO_RUN",
    s8_framed_C4_FF_RUN => "C4_FF_RUN",
    s8_framed_C4_ALTERNATING => "C4_ALTERNATING",
    s8_framed_C4_ALLBYTE_X8 => "C4_ALLBYTE_X8",
    s8_framed_C4_TWO_BLOCKS => "C4_TWO_BLOCKS",
    s8_framed_C4_FOUR_BLOCKS => "C4_FOUR_BLOCKS",
    s8_framed_C5_MEMOIRE => "C5_MEMOIRE",
    s8_framed_C5_CJK => "C5_CJK",
    s8_framed_C5_EMOJI => "C5_EMOJI",
    s8_framed_C5_COMBINING => "C5_COMBINING",
    s8_framed_C5_RTL => "C5_RTL",
    s8_framed_C5_EMBEDDED_NUL => "C5_EMBEDDED_NUL",
    s8_framed_C5_U1F3B6 => "C5_U1F3B6",
    s8_framed_C6_1MIB => "C6_1MIB",
);

// ============================================================================
// Malformed blobs (rejected structurally)
// ============================================================================
#[test]
fn s4_malformed_bad_magic_detected() {
    let blob = GOLDEN_BLOB_C4_MALFORMED_BAD_MAGIC;
    assert_eq!(&blob[..4], b"MEM4");
    assert!(decode_bytes_with_header(blob).is_none());
}

#[test]
fn s4_malformed_bad_version_detected() {
    let blob = GOLDEN_BLOB_C4_MALFORMED_BAD_VERSION;
    assert_eq!(blob[4], 3);
    assert!(decode_bytes_with_header(blob).is_none());
}

#[test]
fn s4_malformed_crc_flip_detected() {
    assert!(decode_bytes_with_header(GOLDEN_BLOB_C4_MALFORMED_CRC_FLIP).is_none());
}

#[test]
fn s4_malformed_length_overrun_detected() {
    assert!(decode_bytes_with_header(GOLDEN_BLOB_C4_MALFORMED_LENGTH_OVERRUN).is_none());
}

#[test]
fn s4_malformed_truncated_header_detected() {
    let blob = GOLDEN_BLOB_C4_MALFORMED_TRUNC12;
    assert_eq!(blob.len(), 12);
    assert!(decode_bytes_with_header(blob).is_none());
}

// ============================================================================
// Supporting checks
// ============================================================================
#[test]
fn crc32_computed_correctly_for_test_payloads() {
    assert_eq!(crc32(&[]), 0x0000_0000);
    assert_eq!(crc32(b"A"), 0xD3D9_9E8B);
    assert_eq!(crc32(b"123456789"), 0xCBF4_3926);
}

#[test]
fn zlib_roundtrip_works_for_all_vectors() {
    for vector in mem3_vectors() {
        let compressed = zlib_compress(&vector.payload).unwrap();
        assert_eq!(
            zlib_decompress(&compressed).unwrap(),
            vector.payload,
            "{}: zlib roundtrip",
            vector.id
        );
    }
}

#[test]
fn header_structure_is_correct() {
    let payload = b"test payload";
    let encoded = mem3_encode_bytes(payload);
    let rs_payload_len = ReedSolomonECC::new()
        .encode(&zlib_compress(payload).unwrap())
        .unwrap()
        .len();
    assert_eq!(&encoded[..4], HEADER_MAGIC);
    assert_eq!(encoded[4], HEADER_VERSION);
    assert_eq!(
        u32::from_le_bytes([encoded[5], encoded[6], encoded[7], encoded[8]]),
        rs_payload_len as u32
    );
}
