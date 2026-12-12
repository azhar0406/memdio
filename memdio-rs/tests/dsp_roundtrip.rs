use memdio_rs_native::{decode_from_signal, encode_to_signal};

fn cases() -> Vec<String> {
    vec![
        "Hello, World!".to_string(),
        "The quick brown fox jumps over the lazy dog. ".to_string(),
        "café ☕ 123".to_string(),
        "こんにちは🌍".to_string(),
        String::new(),
        "x".to_string(),
        "a".repeat(200),
    ]
}

#[test]
fn rust_encode_decode_roundtrip() {
    for text in cases() {
        let sig = encode_to_signal(&text).expect("encode");
        let back = decode_from_signal(&sig).expect("decode");
        assert_eq!(back, text, "roundtrip failed for {text:?}");
    }
}
