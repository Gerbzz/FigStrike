# FigStrike

**Open-source native interface design and interactive prototyping in Rust**, published by **PWDS (Pro WebDev Solutions)** as part of the PWDS Strike Suite (`Gerbzz/FigStrike`).

## Architecture

FigStrike is organized as a multi-crate Rust workspace (Edition 2024, MSRV 1.95) with a strict separation between the headless document engine and the native egui/wgpu desktop frontend:

- **Applications (`apps/`):**
  - `apps/figcraft` (`figcraft.exe`) — Native desktop editor built on `eframe`/`egui` + `wgpu`, embedding multi-size Windows icon/version resources and custom frame handling.
  - `apps/figcraft-cli` (`figcraft-cli.exe`) — Headless CLI for document inspection, scripted command execution, PNG/SVG/PDF/VectorDrawable export, and MCP server integration.
  - `apps/figcraft-server` (`figcraft-server`) — Self-hosted live collaboration service.
  - `apps/figcraft-web` — Browser (`wasm32-unknown-unknown`) frontend build.
- **Core Crates (`crates/`):**
  - `doc`, `geom`, `color`, `layout`, `text`, `pathops`, `render` — Document graph, auto layout, BiDi/CJK text shaping, boolean geometry, and software/GPU rendering.
  - `format`, `svg`, `pdf`, `vectordrawable` — `.figcraft` persistence, `.fig`/Sketch import, and vector/print export codecs.
  - `engine`, `tools`, `collab`, `collab-net`, `plugin`, `mcp`, `agent` — Command-driven engine, interactive tools, collaboration sync, metered Wasm plugin host, and MCP/agent integration.
  - `ui-egui` — Desktop and web UI shell, panels, motion timeline, prototype presenter, and PWDS/FigStrike branding surfaces.
- **Plugins (`plugins/`):** Standalone `wasm32` workspace housing the plugin SDK and example plugins (`cargo xtask plugins`).

## Upstream Baseline

- **Upstream repository:** [`storytold/figcraft`](https://github.com/storytold/figcraft)
- **Pinned baseline:** `v0.21.0` (`c728e39d7a57c876335f94334e0bd279ce1a8ba9`, +7,706 commits ahead of the prior v0.6.0 base)
- **Pinned shared libraries:**
  - `storytold/craft-libs` @ `d4d1ef7687474a45a8201b3b75aaedfb707306f5`
  - `storytold/egui` @ `600b52a40c0198f45567e3768eb359182aae7675`
  - `storytold/winit` @ `60d49bec0ab21a0f085dd0f89587771d42fdeda4`

See [SOURCE_SCOPE.md](SOURCE_SCOPE.md) and [ATTRIBUTION.md](ATTRIBUTION.md) for full provenance and asset credits.

## Strike Branding & Customizations

1. **First-party identity & icons:**
   - Original FigStrike vector/PNG/ICO assets (`assets/branding/FigStrike.ico`, `FigStrike-icon-128.png`, `FigStrike-icon-256.png`, `FigStrike-logo.svg`, `FigStrike-logo.png`) and approved PWDS publisher mark (`assets/branding/PWDS-logo.png`).
   - Windows PE version metadata (`ProductName = "FigStrike"`, `CompanyName = "Pro WebDev Solutions"`), window title, About banner, and app ID (`com.pwds.figstrike`).
   - All user-facing repository, help, issue-tracker, and packaging URLs point to `https://github.com/Gerbzz/FigStrike`.
2. **Isolated user data directories:**
   - Desktop settings, recovery copies, and plugins resolve to `%APPDATA%\FigStrike` on Windows (`FIGSTRIKE_CONFIG_DIR` override supported).
   - Downloaded icon libraries resolve to `FigStrike/Icons` in the platform app data folder.
   - Placing an empty `portable` marker file next to `figcraft.exe` keeps settings in `config/` beside the binary.
3. **Disabled upstream auto-updater:**
   - Self-update hooks are disabled unconditionally at startup (`fig.disable_updates()`), Help menu update triggers are hidden, and `UPDATE_APP` metadata is cleanly bound to `Gerbzz/FigStrike` / `PWDS`.
4. **Upstream compatibility preserved:**
   - Binary/package names (`figcraft`, `figcraft-cli`), `.figcraft` file format, and JSON control/MCP protocols remain compatible with existing files and automation scripts.
5. **Launcher metadata:**
   - Root [`strike-app.json`](strike-app.json) declares canonical PWDS Strike Launcher metadata (`id`, `repo`, `binary_name`, `portable_zip_pattern`, `appdata_dir`, and release workflow).

## Build & Local Development

Requires Rust `1.95` or newer and platform graphics/windowing dependencies (Windows SDK on Windows):

```powershell
git clone -c core.autocrlf=false https://github.com/Gerbzz/FigStrike.git
cd FigStrike

# Build desktop editor and headless CLI
cargo build --release --locked -p figcraft -p figcraft-cli

# Launch editor with a sample document
cargo run --locked -p figcraft -- examples/ridgeline-app.figcraft

# Inspect or export via CLI
cargo run --locked -p figcraft-cli -- info examples/ridgeline-app.figcraft
cargo run --locked -p figcraft-cli -- export examples/ridgeline-app.figcraft -o exports/ --format png
```

## Windows Release Workflow

Windows x64 portable builds are produced by [`.github/workflows/release-windows.yml`](.github/workflows/release-windows.yml) on `windows-latest`:

- **Triggers:** manual `workflow_dispatch` (optional `version` override) and `v*` tag pushes.
- **Build flags:** `FIGCRAFT_BUILD_CHANNEL=stable`, `FIGCRAFT_REQUIRE_WINRES=1`, static MSVC CRT (`-C target-feature=+crt-static`), building `-p figcraft -p figcraft-cli` for `x86_64-pc-windows-msvc`.
- **Verification:** validates WiX/shortcut icon references (`packaging/windows/check-icons.ps1`), PE x64 headers, GUI (`2`) / Console (`3`) subsystems, `ProductName = "FigStrike"`, and `figcraft-cli.exe --version`.
- **Artifacts:**
  - `FigStrike-windows-x64.zip` (contains `figcraft.exe`, `figcraft-cli.exe`, `portable` marker, `strike-app.json`, docs, and license/attribution files)
  - `build-manifest.json` (version, tag, commit SHA, binary names, archive size, and SHA-256 checksums)
  - `SHA256SUMS.txt`
- **Publishing:** uploads workflow artifacts on every run and publishes a GitHub Release automatically on `v*` tags.

## Licensing

Upstream FigCraft software and original FigStrike icons/code are dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), with upstream notices preserved in [NOTICE](NOTICE). The PWDS publisher mark is governed by [`assets/branding/LICENSE-brand.txt`](assets/branding/LICENSE-brand.txt). FigStrike is an independent fork by PWDS and is not affiliated with or endorsed by ArtCraft or Figma.
