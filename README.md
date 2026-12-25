<p align="center">
  <img src="assets/branding/FigStrike-logo.svg" alt="FigStrike product logo" width="128" height="128">
</p>

<p align="center">
  <img src="assets/branding/PWDS-logo.png" alt="PWDS publisher mark" width="120">
</p>
<p align="center"><strong>Published by PWDS</strong></p>
<h1 align="center">FigStrike</h1>

**Open-source interface design and prototyping in Rust.** Create screens on a native canvas, build reusable design systems, animate prototypes on a motion timeline, and automate document work through the same command engine used by the editor.

FigStrike is an independent PWDS Strike application built on the Rust [FigCraft](https://github.com/storytold/figcraft) v0.21.0 foundation (`c728e39d7a57c876335f94334e0bd279ce1a8ba9`). The workspace includes the native egui/wgpu desktop editor, document engine, CLI, MCP server, web frontend, and collaboration service.

**Status:** active source upgrade (`upgrade/craft-20261225`, upgraded +7,706 upstream commits from v0.6.0 to v0.21.0). No public installer or release is offered yet.

## Highlights in the v0.21.0 upgrade

- **Canvas & design systems:** frames, layers, vector paths, boolean ops, text/CJK/BiDi shaping, auto layout, components/variants, library relinking, styles, variables, and built-in UI kit.
- **Prototyping & motion:** interactive prototype preview, motion timeline playback, audio tracks, and VectorDrawable export alongside PNG, SVG, and PDF.
- **First-party FigStrike identity:** multi-size `FigStrike.ico` Windows resource icon, FigStrike runtime window/sidebar icon and two-tone wordmark, approved PWDS About banner, isolated `%APPDATA%\FigStrike` settings directory, and disabled upstream auto-update checks.
- **File & CLI compatibility:** retains `.figcraft` file compatibility, `figcraft` / `figcraft-cli` binaries, shared JSON control channel, and MCP tooling.

## Native UI preview (historical v0.6.0 Windows capture)

![FigStrike native editor with a repository-generated synthetic fixture](docs/evidence/figstrike-windows-native-edited-20261023.png)

*Unmodified 1024x768 native frame captured on a hosted Windows 2025 runner on 23 October 2026 in [run 40019695994](https://github.com/Gerbzz/FigStrike/actions/runs/40019695994) (`archive/pre-20261225`). [Source, hashes and limits](docs/evidence/figstrike-windows-native-edited-20261023.provenance.json).*

## Build from source

Install Rust 1.95 or newer (verified toolchain metadata on Rust 1.96.1) and native graphics/windowing libraries for your OS.

```sh
git clone -c core.autocrlf=false https://github.com/Gerbzz/FigStrike.git
cd FigStrike
cargo build --locked -p figcraft -p figcraft-cli
cargo run --locked -p figcraft -- examples/ridgeline-app.figcraft
cargo run --locked -p figcraft-cli -- info examples/ridgeline-app.figcraft
cargo run --locked -p figcraft-cli -- export examples/ridgeline-app.figcraft -o exports/ --format png
```

For architecture, CLI, and control protocol details, see [docs/architecture.md](docs/architecture.md), [docs/cli.md](docs/cli.md), [docs/control-protocol.md](docs/control-protocol.md), and [SOURCE_SCOPE.md](SOURCE_SCOPE.md).

## Credits and licenses

The application foundation is pinned to [FigCraft commit `c728e39d7a57c876335f94334e0bd279ce1a8ba9`](https://github.com/storytold/figcraft/commit/c728e39d7a57c876335f94334e0bd279ce1a8ba9) (v0.21.0). FigStrike is an independent modified fork. The upstream [MIT](LICENSE-MIT) and [Apache-2.0](LICENSE-APACHE) licenses and [NOTICE](NOTICE) remain intact; all bundled assets are credited in [ATTRIBUTION.md](ATTRIBUTION.md).

FigStrike is published by PWDS (Pro WebDev Solutions). The PWDS mark has [separate brand terms](assets/branding/LICENSE-brand.txt). FigStrike is not affiliated with or endorsed by ArtCraft or Figma.
