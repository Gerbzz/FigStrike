<p align="center">
  <a href="https://gerbzz.github.io/FigStrike/"><strong>FigStrike website</strong></a>
  &nbsp; · &nbsp; <a href="https://github.com/Gerbzz/FigStrike/releases/latest">Windows download</a>
  &nbsp; · &nbsp; <a href="https://gerbzz.github.io/FigStrike/#ch-timeline">Gallery</a>
</p>

<p align="center">
  <img src="assets/branding/FigStrike-logo.png" alt="FigStrike product logo" width="128" height="128" />
</p>

<h1 align="center">FigStrike</h1>

<p align="center">
  <strong>Open-source interface design, interactive prototyping, and scriptable automation in pure Rust.</strong>
</p>

<p align="center">
  Native Rust (egui / wgpu) &nbsp; · &nbsp; Windows x64 &nbsp; · &nbsp; <a href="LICENSE-MIT">MIT</a> / <a href="LICENSE-APACHE">Apache-2.0</a> &nbsp; · &nbsp; <a href="https://github.com/Gerbzz/FigStrike/actions/workflows/release-windows.yml">Windows CI builds</a> &nbsp; · &nbsp; <a href="https://github.com/Gerbzz/FigStrike/releases/latest">SHA-256 checksums</a>
</p>

<p align="center">
  <a href="https://gerbzz.github.io/FigStrike/"><img src="docs/assets/figstrike-workspace.png" width="100%" alt="FigStrike native editor showing responsive mobile screens, auto layout inspector, and variable modes" /></a>
</p>

<p align="center">
  <img src="docs/assets/figstrike-overview.svg" width="100%" alt="Design, Prototype, and Automate in FigStrike" />
</p>

## Quick Start

1. Download **`FigStrike-windows-x64.zip`** from the [latest Windows release](https://github.com/Gerbzz/FigStrike/releases/latest) (or build from source below).
2. Extract the archive and open **`figcraft.exe`** for the native desktop editor. The included `portable` marker keeps settings in `config\` beside the executable; delete `portable` to store settings in `%APPDATA%\FigStrike`.
3. Open a sample document such as `examples/ridgeline-app.figcraft`, or run **`figcraft-cli.exe`** from PowerShell to inspect, export, convert, or launch the stdio MCP server:

```powershell
.\figcraft-cli.exe info examples\ridgeline-app.figcraft
.\figcraft-cli.exe export examples\ridgeline-app.figcraft -o exports\ --format png
```

> Verify release downloads in PowerShell with `Get-FileHash .\FigStrike-windows-x64.zip -Algorithm SHA256` and compare against `SHA256SUMS.txt` or `build-manifest.json` attached to the same release.

## Workspace & Workflows

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="docs/assets/figstrike-components.png"><img src="docs/assets/figstrike-components.png" width="100%" alt="Component sets, variants, and built-in UI kit in FigStrike" /></a>
      <br/><strong>Design systems &amp; variants</strong><br/>
      Build component sets with property matrices, auto layout (row, wrap, and CSS-style grid), local/team libraries, styles, and Light/Dark variable modes.
    </td>
    <td width="50%" valign="top">
      <a href="docs/assets/figstrike-vector.png"><img src="docs/assets/figstrike-vector.png" width="100%" alt="Vector networks, Bezier handles, boolean operations, and gradients" /></a>
      <br/><strong>Vector networks &amp; booleans</strong><br/>
      Edit cubic Bézier networks, non-destructive boolean groups, stroke outlines, gradients, blurs, glass effects, and Display P3 color profiles.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="docs/assets/figstrike-prototype.png"><img src="docs/assets/figstrike-prototype.png" width="100%" alt="Interactive prototype flows and transitions across mobile frames" /></a>
      <br/><strong>Prototyping &amp; motion timeline</strong><br/>
      Wire multi-screen flows, preview interactions natively or as standalone HTML, and animate keyframes with audio tracks exported to H.264 MP4 or VP9 WebM.
    </td>
    <td width="50%" valign="top">
      <a href="docs/assets/figstrike-devmode.png"><img src="docs/assets/figstrike-devmode.png" width="100%" alt="Developer Mode component playground, annotations, and generated React code" /></a>
      <br/><strong>Developer Mode &amp; automation</strong><br/>
      Inspect spacing, test variants in the playground, generate React/CSS/SVG/VectorDrawable/PDF output, and drive all 697 engine commands through CLI scripts, Wasm plugins, or MCP.
    </td>
  </tr>
</table>

### First-Party Strike Identity & Compatibility

- **Isolated PWDS Strike build:** multi-size `FigStrike.ico` Windows resource icon, FigStrike runtime window/sidebar icon and wordmark, approved PWDS About banner, isolated `%APPDATA%\FigStrike` settings directory (`FIGSTRIKE_CONFIG_DIR` supported), and disabled upstream auto-update checks.
- **Self-hosted collaboration:** optional real-time sync with live cursors, spotlighting, comments, and join codes through your own `figcraft-server` — no mandatory cloud accounts.
- **Open file & CLI compatibility:** preserves `.figcraft` archives, `figcraft` / `figcraft-cli` binaries, JSON control channel, MCP tooling, and best-effort `.fig` / `.sketch` / `.xd` / `.penpot` / SVG import.

## Development

<details>
<summary><strong>Workspace guide</strong> · Layered Rust crates, apps, and Wasm plugin SDK</summary>

| Area | Packages | What it does |
| --- | --- | --- |
| **Applications** | `apps/figcraft`, `apps/figcraft-cli`, `apps/figcraft-server`, `apps/figcraft-web` | Native egui/wgpu desktop editor, headless CLI & MCP entrypoint, self-hosted collaboration server, and WebAssembly browser build. |
| **Scene & Rendering** | `figcraft-geom`, `figcraft-color`, `figcraft-doc`, `figcraft-layout`, `figcraft-text`, `figcraft-pathops`, `figcraft-render` | Persistent document graph (`imbl`), auto layout & CSS grids, HarfRust/BiDi/CJK text shaping, boolean geometry (`linesweeper`), and retained parallel `tiny-skia` rasterizer. |
| **Formats & Codecs** | `figcraft-format`, `figcraft-svg`, `figcraft-pdf`, `figcraft-vectordrawable` | Atomic `.figcraft` persistence, `.fig`/`.sketch`/`.xd`/`.penpot`/RAW import, plus SVG, print CMYK PDF (`krilla`), Android VectorDrawable, and video export. |
| **Engine & Ecosystem** | `figcraft-engine`, `figcraft-ui-egui`, `figcraft-collab`, `figcraft-collab-net`, `figcraft-plugin`, `figcraft-mcp`, `figcraft-agent` | 697-command headless engine with `Arc` undo snapshots, UI3 desktop shell, WebSocket multiplayer hub, metered `wasmi` plugin sandbox, and folder-confined MCP server. |

For architecture, CLI, MCP, and provenance documentation, see [docs/architecture.md](docs/architecture.md), [docs/cli.md](docs/cli.md), [docs/mcp.md](docs/mcp.md), [docs/control-protocol.md](docs/control-protocol.md), [PROJECT.md](PROJECT.md), and [SOURCE_SCOPE.md](SOURCE_SCOPE.md).

</details>

<details>
<summary><strong>Build and verify from source (Windows PowerShell)</strong></summary>

Requires Rust **1.95** or newer (verified toolchain metadata on Rust 1.96.1) and native graphics/windowing libraries (Windows SDK on Windows):

```powershell
git clone -c core.autocrlf=false https://github.com/Gerbzz/FigStrike.git
cd FigStrike

# Build native desktop editor and headless CLI
$env:FIGCRAFT_BUILD_CHANNEL = 'stable'
$env:FIGCRAFT_REQUIRE_WINRES = '1'
cargo build --release --locked -p figcraft -p figcraft-cli

# Verify Windows installer icon references
.\packaging\windows\check-icons.ps1

# Launch editor with a sample document
cargo run --locked -p figcraft -- examples\ridgeline-app.figcraft

# Inspect and export via headless CLI
cargo run --locked -p figcraft-cli -- info examples\ridgeline-app.figcraft
cargo run --locked -p figcraft-cli -- export examples\ridgeline-app.figcraft -o exports\ --format png
```

</details>

## Credits, Provenance & Licenses

<p align="center">
  <img src="assets/branding/PWDS-logo.png" alt="PWDS publisher mark" width="120" />
</p>

The application foundation is pinned to [FigCraft commit `c728e39d7a57c876335f94334e0bd279ce1a8ba9`](https://github.com/storytold/figcraft/commit/c728e39d7a57c876335f94334e0bd279ce1a8ba9) (v0.21.0). FigStrike is an independent modified fork. The upstream [MIT](LICENSE-MIT) and [Apache-2.0](LICENSE-APACHE) licenses and [NOTICE](NOTICE) remain intact; all bundled assets are credited in [ATTRIBUTION.md](ATTRIBUTION.md).

Official Windows x64 portable builds (`FigStrike-windows-x64.zip`, `build-manifest.json`, and `SHA256SUMS.txt`) are built on GitHub-hosted runners via [`.github/workflows/release-windows.yml`](.github/workflows/release-windows.yml) with optional Azure Artifact Signing when configured.

FigStrike is published by **PWDS (Pro WebDev Solutions)**. The PWDS mark has [separate brand terms](assets/branding/LICENSE-brand.txt). FigStrike is not affiliated with or endorsed by ArtCraft or Figma.
