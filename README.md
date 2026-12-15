# LegacyRust

A Rust toolchain for embedding native Rust code in ARMv7 iOS applications. LegacyRust supplies a Rust 1.90.0 host compiler, Cargo 1.91.0-nightly, an ARMv7 target specification and the corresponding freestanding runtime libraries. It enables Rust components to be linked into applications written in Swift, Objective-C, C or other languages.

## Features

- macOS ARM64 and x86_64 host packages.
- ARMv7 `no_std` target with `core` and `compiler_builtins`.
- Static library compilation with abort-on-panic configuration.
- Integration with [LegacyXcode](https://github.com/zirk-a/LegacyXcode) and a standalone compiler helper.

## Downloads

| Package | Purpose |
| --- | --- |
| [macOS ARM64](https://github.com/zirk-a/LegacyRust/releases/download/v0.1/LegacyRust-0.1-macos-arm64.tar.gz) | Apple Silicon host |
| [macOS x86_64](https://github.com/zirk-a/LegacyRust/releases/download/v0.1/LegacyRust-0.1-macos-x86_64.tar.gz) | Intel host |
| [Source archive](https://github.com/zirk-a/LegacyRust/releases/download/v0.1/LegacyRust-0.1-sources.tar.gz) | Target specification and standalone helper |

## Use with LegacyXcode

Download the package matching your Mac and follow the [LegacyXcode installation guide](https://github.com/zirk-a/LegacyXcode#install). Select Rust in the installer. Create a Legacy Rust or Legacy Full Stack project, add your `.rs` sources and build using the Legacy Build scheme. The resulting static library is linked into your application.

## Standalone use

Extract the matching host package and use its `legacy-rust.py` helper with the supplied layout and target runtime. See [Standalone/](Standalone/) and `legacy-rust.py --help` for compilation options. Link the resulting ARMv7 static archive into your native application.

## Compatibility and limitations

The supplied target is freestanding, not a complete modern Rust `std` port. Crates requiring `std`, unsupported system APIs or additional native dependencies need separate integration. The primary target is iOS 5–10; iOS 4.1 is experimental through LegacyXcode. Host validation to date covers Apple Silicon only.

## Related projects

| Project | Purpose |
| --- | --- |
| [LegacyXcode](https://github.com/zirk-a/LegacyXcode) | Xcode integration, project templates and application packaging |
| [LegacySwift](https://github.com/zirk-a/LegacySwift) | Swift runtime and compatibility linkers |
| [LegacyGo](https://github.com/zirk-a/LegacyGo) | Go compiler and ARMv7 runtime |
| [LegacyRust](https://github.com/zirk-a/LegacyRust) | Rust compiler and ARMv7 target |
| [LegacyWasm](https://github.com/zirk-a/LegacyWasm) | WAMR and CyberKit embedded runtimes |

## Credits and licenses

See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) and the `licenses/` directory for upstream components and their respective licenses. Apple SDKs and tools must be obtained separately through legitimate installations.

Based on Rust and its upstream compiler/runtime projects. Their licenses and notices are retained.
