use memdio_rs_native::{
    crc32, decode, encode, zlib_compress, zlib_decompress, ReedSolomonECC, HEADER_SIZE,
};

#[test]
fn full_pipeline_roundtrip() {
    for text in [
        "Hello, World! 12345",
        "The quick brown fox jumps over the lazy dog. ",
        "User bought 3 units of the orange chair for $240 on March 15, 2025.",
    ] {
        let sig = encode(text);
        assert_eq!(
            decode(&sig).as_deref(),
            Some(text),
            "roundtrip failed for {text:?}"
        );
    }
}

#[test]
fn crc32_matches_python_empty_and_text() {
    // zlib.crc32(b"") == 0
    assert_eq!(crc32(b""), 0);
    assert_eq!(crc32(b"MEM3"), 0xC46C4089); // zlib.crc32(b"MEM3") reference value
}

#[test]
fn zlib_roundtrip() {
    let data = b"hello world ".repeat(100);
    let comp = zlib_compress(&data).unwrap();
    assert!(comp.len() < data.len());
    assert_eq!(zlib_decompress(&comp).unwrap(), data);
}

#[test]
fn ecc_roundtrip_chunked() {
    let data: Vec<u8> = (0..500usize).map(|i| (i % 256) as u8).collect();
    let encoded = ReedSolomonECC::new().encode(&data).unwrap();
    assert!(encoded.len() >= data.len());
    // decode of the clean payload returns the payload (data shard prefix)
    let decoded = ReedSolomonECC::new().decode(&encoded).unwrap();
    assert_eq!(&decoded[..data.len()], &data[..]);
}

#[test]
fn header_size_constant() {
    assert_eq!(HEADER_SIZE, 13);
}
