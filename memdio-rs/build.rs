// Portable link configuration for the memdio-rs crate.
//
// Background: the crate is `crate-type = ["cdylib", "rlib"]`. The distributable
// artifact is the cdylib (the `memdio_rs_native` Python extension). For the
// wheel to be portable, the cdylib must NOT dynamically link libpython: its
// CPython symbols (`Py_None`, `Py_Dealloc`, …) must stay undefined, resolved
// by the host interpreter at `dlopen` time — the standard `extension-module`
// contract.
//
// How this file achieves that
// ---------------------------
// `Cargo.toml` enables pyo3's `extension-module` feature. With that feature
// on, pyo3-ffi's own build script does NOT emit its unscoped
// `cargo:rustc-link-lib=python<version>` directive for macOS/Linux targets
// (it only links libpython itself on Windows/AIX/Android, where extension
// modules are required to link `pythonXY`). That was the root cause of the
// Round-1/Round-2 "libpython leak": without `extension-module`, pyo3-ffi
// emitted `cargo:rustc-link-lib` for EVERY target — the standalone test/bench
// binaries *and* the cdylib.
//
// On macOS, a dylib with undefined symbols additionally needs the linker to
// allow them, so we emit `-undefined -dynamic_lookup` scoped to the cdylib via
// `cargo:rustc-cdylib-link-arg` (the exact flags pyo3 uses for extension
// modules). On Linux, undefined symbols in a shared object are resolved lazily
// by default, so no flags are needed there.
//
// What this file does about tests and benches
// --------------------------------------------
// `extension-module` removes libpython from ALL targets, including the
// standalone `cargo test` / bench binaries, which embed pyo3-generated code
// and therefore need the CPython symbols resolvable at link time. This build
// script re-adds the libpython link for exactly those targets, scoped so the
// cdylib never sees it:
//
//   1. Integration tests (`tests/*.rs`) get `-l<lib>` / `-L<libdir>` through
//      `cargo:rustc-link-arg-tests` (applies to integration-test targets only).
//   2. Benches get the same through `cargo:rustc-link-arg-benches`.
//   3. The lib's own unit tests are NOT covered by `cargo:rustc-link-arg-tests`
//      (Cargo applies that to integration tests only), so `src/lib.rs` includes
//      a build-script-generated `#[cfg(test)]` module holding a live
//      `#[link(name = "<lib>")] extern "C"` block (see OUT_DIR/
//      python_test_link.rs). `#[cfg(test)]` code only exists when the lib is
//      compiled as a test target, so the cdylib/rlib builds never contain it.
//      The `#[link]` block is kept alive by a `#[used]` function-pointer static
//      (rustc drops unused extern blocks and would not emit the `-l` flag).
//   4. The `-L<libdir>` search path itself is emitted with the unscoped
//      `cargo:rustc-link-search` directive: adding a search path never links
//      anything, so this cannot re-introduce the cdylib leak — it only lets
//      the linker of the test/bench binaries find `lib<lib>.so/.dylib`.
//
// The interpreter (and thus `lib_name` / `lib_dir`) is discovered with
// `pyo3-build-config` — the same resolver pyo3-ffi itself uses (`PYO3_PYTHON`,
// `PYO3_CONFIG_FILE`, `PATH`), so tests always link the same interpreter
// configuration the extension was built against. No Python path is hardcoded.
//
// Interpreter requirement
// -----------------------
// Building this crate requires a discoverable Python interpreter: the wheel
// set is version-specific (cp312/cp311, not abi3), and pyo3-ffi's build script
// rejects a no-interpreter build unless an `abi3-py3*` feature is set
// (`PYO3_NO_PYTHON=1 cargo build` fails with exit 101 by design — see
// `cargo-portability-fix-3-result.md`). The gate is pyo3-ffi's OWN build
// script, not this one. If interpreter resolution fails here, this script
// simply emits no test/bench link lines: it never rescues the build and it
// never touches the cdylib's link set (which pyo3-ffi handles via
// `extension-module`). Tests/benches then fail to link with the linker's own
// undefined-symbol error, which is the expected "no interpreter" symptom.
//
// Platform note
// -------------
// `-undefined -dynamic_lookup` is a macOS/darwin linker option. Gating uses
// the `CARGO_CFG_TARGET_OS` environment variable — NOT `cfg!(target_os=…)`,
// which is evaluated against the HOST when a build script is compiled, and
// would emit Darwin-only flags for a macOS-host cross-build to a non-Darwin
// target (and vice versa).

use std::env;
use std::path::Path;

use pyo3_build_config::pyo3_build_script_impl::{resolve_build_config, target_triple_from_env};

fn main() {
    // Target-aware (NOT host-aware) platform gating; see the platform note above.
    let target_os = env::var("CARGO_CFG_TARGET_OS").unwrap_or_default();
    let target_env = env::var("CARGO_CFG_TARGET_ENV").unwrap_or_default();

    if target_os == "macos" {
        // Keep the cdylib's CPython symbols undefined (resolved at dlopen by
        // the host interpreter) — the `extension-module` link contract.
        // NOTE: the second flag must be `dynamic_lookup` WITHOUT a leading
        // dash (pyo3's own spelling): `-undefined` consumes the next argument
        // as its value, so `-dynamic_lookup` is an invalid value that leaves
        // undefined symbols as link errors on current Xcode linkers.
        println!("cargo:rustc-cdylib-link-arg=-undefined");
        println!("cargo:rustc-cdylib-link-arg=dynamic_lookup");
    }

    // pyo3-ffi links libpython into every target itself on these platforms
    // (mirrors `is_linking_libpython_for_target` in pyo3-build-config), so
    // there is nothing for this script to scope.
    if matches!(target_os.as_str(), "windows" | "aix") || target_env == "android" {
        return;
    }

    // With `extension-module` enabled, pyo3-ffi emits no link lines here, so
    // the standalone test/bench binaries must link libpython themselves.
    let config = match resolve_build_config(&target_triple_from_env()) {
        Ok(build_config) => build_config.interpreter_config,
        Err(_) => return, // no interpreter: see "Interpreter requirement" below
    };

    let Some(lib_name) = config.lib_name().map(str::to_owned) else {
        return;
    };
    let lib_dir = config.lib_dir().unwrap_or_default().to_owned();

    // Search path for the #[cfg(test)] #[link] block in src/lib.rs (and the
    // test/bench links below). A -L path links nothing by itself.
    if !lib_dir.is_empty() {
        println!("cargo:rustc-link-search=native={lib_dir}");
    }

    // Integration tests (tests/*.rs).
    println!("cargo:rustc-link-arg-tests=-l{lib_name}");
    if !lib_dir.is_empty() {
        println!("cargo:rustc-link-arg-tests=-L{lib_dir}");
    }

    // Benches (the [[bench]] target is only built with `--features bench`).
    println!("cargo:rustc-link-arg-benches=-l{lib_name}");
    if !lib_dir.is_empty() {
        println!("cargo:rustc-link-arg-benches=-L{lib_dir}");
    }

    // Generated #[cfg(test)] link block for the lib's own unit tests; see the
    // header comment, point 3. `#[used]` keeps the extern block alive so
    // rustc actually emits the -l flag (unused extern blocks are dropped).
    let out_dir = env::var("OUT_DIR").expect("OUT_DIR is always set for build scripts");
    let content = format!(
        "// Generated by build.rs — links CPython into the lib's unit-test binary\n\
         // only (this module is included under #[cfg(test)] in src/lib.rs).\n\
         #[link(name = \"{lib_name}\")]\n\
         extern \"C\" {{\n\
         \x20   /// Points at a real CPython symbol. Never called: keeping the extern\n\
         \x20   /// block alive is what forces the linker to resolve libpython for\n\
         \x20   /// this test binary.\n\
         \x20   #[link_name = \"Py_GetVersion\"]\n\
         \x20   fn py_test_link_marker() -> *const std::os::raw::c_char;\n\
         }}\n\
         #[used]\n\
         static PY_TEST_LINK_KEEPALIVE: unsafe extern \"C\" fn() -> *const std::os::raw::c_char = py_test_link_marker;\n"
    );
    std::fs::write(Path::new(&out_dir).join("python_test_link.rs"), content)
        .expect("failed to write python_test_link.rs");
}
