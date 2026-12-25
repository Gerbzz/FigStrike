# FigStrike Source Scope & Upgrade Provenance

## Upstream Foundation

- **Upstream repository:** `https://github.com/storytold/figcraft`
- **Previous pinned base (`archive/pre-20261225`):** `102404e8c3d23d86c3490c1a6beff3202bb73e25` (v0.6.0)
- **Current pinned base (`upgrade/craft-20261225`):** `c728e39d7a57c876335f94334e0bd279ce1a8ba9` (v0.21.0, **+7,706 commits** ahead)
- **Upstream shared libraries:**
  - `storytold/craft-libs` @ `d4d1ef7687474a45a8201b3b75aaedfb707306f5`
  - `storytold/egui` @ `600b52a40c0198f45567e3768eb359182aae7675`

## Removed Upstream Items (Safety Hygiene)

Removed in the first commit on `upgrade/craft-20261225`:

- `.github/workflows/*`, `.github/dependabot.yml`, `.github/nightly-*` (prevents `storytold` CI/signing workflows from running on `Gerbzz/FigStrike`)
- `AGENTS.md`, `CLAUDE.md`, `.coderabbit.yaml`, `sonar-project.properties`
- `docs/brand/` (ArtCraft trademarks)
- `assets/app-icon/` (upstream FigCraft chameleon icons)
- `.gitattributes` set to `* -text` for CRLF-safe Windows checkouts

## First-Party FigStrike Modifications

1. **Branding & Icons:**
   - Restored approved first-party assets under `assets/branding/` (`FigStrike-logo.svg`, `FigStrike-logo.png`, `FigStrike-logo.provenance.json`, `PWDS-logo.png`, `LICENSE-brand.txt`).
   - Generated multi-resolution `assets/branding/FigStrike.ico` (16/32/48/64/128/256 px) plus `FigStrike-icon-128.png` and `FigStrike-icon-256.png` from `FigStrike-logo.png`.
   - Wired FigStrike icon, `"FigStrike"` wordmark, `"FigStrike"` window title, `com.pwds.figstrike` app ID, and Windows PE version metadata (`CompanyName = "Pro WebDev Solutions"`, `ProductName = "FigStrike"`) across `apps/figcraft/build.rs`, `apps/figcraft/src/build_channel.rs`, `apps/figcraft/src/services.rs`, `crates/ui-egui/src/brand.rs`, `crates/ui-egui/src/theme.rs`, `crates/ui-egui/src/channel.rs`, `crates/ui-egui/src/framework.rs`, `crates/ui-egui/src/dialogs.rs`, and `crates/ui-egui/src/home.rs`.
   - Replaced all upstream `getartcraft.com` / `storytold/figcraft/issues` links with `https://github.com/Gerbzz/FigStrike`.
2. **Isolated User Data Directory:**
   - Set `APP_ID = "FigStrike"` in `apps/figcraft/src/services.rs` and `SETTINGS_ID = "FigStrike"` in `apps/figcraft-cli/src/live.rs`, isolating settings/recovery/plugins under `%APPDATA%\FigStrike` on Windows (`FIGSTRIKE_CONFIG_DIR` override supported).
3. **Upstream Auto-Update Disabled:**
   - Disabled `craft_update::self_update::finish(...)` startup hook and called `fig.disable_updates()` unconditionally in `apps/figcraft/src/main.rs`.
   - Hid the Help menu "Check for updates…" entry whenever updates are disabled (`crates/ui-egui/src/toolbar.rs`).
4. **Manifest Boundary:**
   - Updated root `Cargo.toml` repository URL to `https://github.com/Gerbzz/FigStrike`.
   - Stripped `license.workspace = true` on modified first-party manifests (`apps/figcraft/Cargo.toml`, `apps/figcraft-cli/Cargo.toml`, `crates/ui-egui/Cargo.toml`).
5. **Compatibility Kept:**
   - Internal Cargo package names (`figcraft`, `figcraft-cli`, `figcraft-*`) and `.figcraft` file format remain compatible with upstream files and automation scripts.
   - Prior M3 component-aware duplicate/clipboard copy backport (`de28b175` in `archive/pre-20261225`) is already superseded natively in upstream v0.21.0.
