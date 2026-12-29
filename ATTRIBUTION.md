# Attribution

Every asset bundled in this repository (images, icons, fonts, data files) is listed here with its
author, source and licence. `cargo xtask assets` fails if a file under `assets/` or
`docs/images/` is missing from this list.

FigStrike's user-interface icons are drawn in code (`crates/ui-egui/src/icons.rs`): original upstream
work, MIT OR Apache-2.0. The optional libraries below are for use in documents.

## Assets in this repository

| Path | Author | Source | Licence | Notes |
|---|---|---|---|---|
| `assets/branding/FigStrike-logo.svg` | FigStrike contributors (original vector artwork) | Original work; see `assets/branding/FigStrike-logo.provenance.json` | MIT OR Apache-2.0 (`LICENSE-MIT`, `LICENSE-APACHE`) | FigStrike product mark master SVG |
| `assets/branding/FigStrike-logo.png` | FigStrike contributors (original vector artwork) | Original work; see `assets/branding/FigStrike-logo.provenance.json` | MIT OR Apache-2.0 (`LICENSE-MIT`, `LICENSE-APACHE`) | FigStrike 1024x1024 RGBA PNG |
| `assets/branding/FigStrike-icon-256.png`, `assets/branding/FigStrike-icon-128.png`, `assets/branding/FigStrike.ico` | FigStrike contributors | Derived from `assets/branding/FigStrike-logo.png` (multi-size 16/32/48/64/128/256 Windows ICO and runtime PNGs) | MIT OR Apache-2.0 (`LICENSE-MIT`, `LICENSE-APACHE`) | Runtime window icon, UI brand icon, and Windows executable resource icon |
| `assets/branding/FigStrike-logo.provenance.json` | FigStrike contributors | Original provenance manifest for `FigStrike-logo.svg` and `FigStrike-logo.png` | MIT OR Apache-2.0 | SHA-256 provenance record |
| `assets/branding/PWDS-logo.png` | Pro WebDev Solutions | Existing approved mark from `Gerbzz/PWDS-Strike-Launcher`, copied byte for byte | Separate PWDS brand terms in [`assets/branding/LICENSE-brand.txt`](assets/branding/LICENSE-brand.txt) | FigStrike About banner and README publisher mark; SHA-256 `B4C19554261C06EFCA0EE81879BC9CCCAFBEF7FDE84E92328354324E39670C18` |
| `assets/libraries/` (`ui-kit.json`, `ui-kit.figcraft`) | FigCraft contributors | Original upstream work: built-in UI kit library from `storytold/figcraft` (`e6aa433d895ec90e7b48083032fc19bddd288933`) | MIT OR Apache-2.0 | Text names Inter (OFL, from craft-fonts or the system); font not embedded |
| `docs/evidence/` (all files) | FigStrike contributors | Retained synthetic native Windows/Linux verification captures, crops, and JSON reports from `Gerbzz/FigStrike` | MIT OR Apache-2.0 (PWDS mark subject to `assets/branding/LICENSE-brand.txt`) | Historical provenance captures from `archive/pre-20261225` |
| `docs/images/` (all screenshots and exports: `shot-*.png`, `art-*.png`) | FigCraft contributors | Upstream synthetic demo screenshots and exports from `storytold/figcraft` | MIT OR Apache-2.0 | No third-party artwork |
| `examples/*.figcraft` | FigCraft contributors | Synthetic demo documents built through FigCraft's command API; invented copy, shapes and vectors drawn from scratch, no images or embedded fonts | MIT OR Apache-2.0 | Text uses Inter (OFL, from craft-fonts or the system); no third-party artwork |

## Upstream foundation provenance

| Component | Upstream repository | Pinned revision | Licence |
|---|---|---|---|
| FigCraft application engine & UI | `https://github.com/storytold/figcraft` | `e6aa433d895ec90e7b48083032fc19bddd288933` (v0.21.0 + 102 upstream commits) | MIT OR Apache-2.0 |
| Craft shared libraries (`craft-libs`) | `https://github.com/storytold/craft-libs` | `d4d1ef7687474a45a8201b3b75aaedfb707306f5` | MIT OR Apache-2.0 |
| egui fork | `https://github.com/storytold/egui` | `600b52a40c0198f45567e3768eb359182aae7675` | MIT OR Apache-2.0 |

Upstream ArtCraft trademarks (`docs/brand/`), upstream chameleon icons (`assets/app-icon/`), upstream CI workflows (`.github/workflows/*`), and upstream agent rules (`AGENTS.md`, `CLAUDE.md`) are removed in FigStrike.

## Translations

| Language | Catalog | Notes |
|---|---|---|
| Japanese (`ja`) | `crates/ui-egui/locales/ja.toml` | Machine-drafted, then completed with AI assistance; native-speaker review still pending; stays a draft until a maintainer approves it. Written clean-room from the English catalog's meaning. |

## Icon libraries downloaded on request

| Path | Author | Source | Licence | Notes |
|---|---|---|---|---|
| `FigStrike/Icons/hugeicons/` (app data) | Hugeicons | [Hugeicons Free, Stroke Rounded](https://github.com/hugeicons/hugeicons/tree/main/packages/core-free-icons), [@hugeicons/core-free-icons 4.5.0](https://registry.npmjs.org/@hugeicons/core-free-icons/-/core-free-icons-4.5.0.tgz) | MIT, copyright (c) 2025 Hugeicons, full text in `NOTICE` | On request, verifies archive, converts icon data to SVG and keeps `LICENSE.md` as `LICENSE` beside the icons. No icons are bundled. |
| `FigStrike/Icons/tabler/` (app data) | Paweł Kuna | [Tabler Icons](https://github.com/tabler/tabler-icons), [@tabler/icons 3.62.0](https://registry.npmjs.org/@tabler/icons/-/icons-3.62.0.tgz) | MIT, full text in `NOTICE` | On request, verifies the archive, stores the SVGs with their licence and substitutes the chosen colour for `currentColor` when reading an icon. |
| `FigStrike/Icons/lucide/` (app data) | Lucide Icons and Contributors, Cole Bemis | [Lucide](https://github.com/lucide-icons/lucide), [lucide-static 1.96.0](https://registry.npmjs.org/lucide-static/-/lucide-static-1.96.0.tgz) | ISC, MIT, full text in `NOTICE` | On request, verifies the archive, stores the SVGs with their licence and substitutes the chosen colour for `currentColor` when reading an icon. |
| `crates/engine/src/icons_tests.rs` (pack mapping test) | FigCraft contributors | The existing synthetic `SQUARE` packed by `tgz` under invented file names | MIT OR Apache-2.0 | No third-party geometry |
| `crates/engine/src/icons_tests.rs` (`MARK`) | FigCraft contributors | Original synthetic path and circle in the package's data format, packed by `tgz` in the test | MIT OR Apache-2.0 | No third-party geometry |

## Fonts (build input, not in this repository)

Release builds may embed fonts from the optional craft-fonts build input
([storytold/craft-fonts](https://github.com/storytold/craft-fonts), `CRAFT_FONTS_DIR`). Its own
`ATTRIBUTION.md` and licence files are authoritative; the packages ship each font's licence.

| Family | Licence | Upstream |
|---|---|---|
| Figtree (the interface font) | SIL Open Font License 1.1 | https://github.com/erikdkennedy/figtree |
| Inter | SIL Open Font License 1.1 | https://github.com/rsms/inter |
| Archivo | SIL Open Font License 1.1 | [Google Fonts / Archivo](https://github.com/google/fonts/tree/6c70c829f09ea345d3590406693220ea35c6553f/ofl/archivo) |
| Roboto, Montserrat, Lato, Open Sans, Poppins, Nunito Sans, Merriweather, Playfair Display, Carlito, Caladea | SIL Open Font License 1.1 | Google Fonts / upstream repositories (see craft-fonts) |
| Liberation Sans, Serif, Mono | SIL Open Font License 1.1 | https://github.com/liberationfonts |
| BIZ UDPGothic, BIZ UDMincho, Shippori Mincho, Noto Sans Arabic, Noto Sans Georgian | SIL Open Font License 1.1 | Google Fonts (see craft-fonts) |
| Noto Sans Thai, Lao, Hebrew, Devanagari, Bengali, Gurmukhi, Gujarati, Oriya, Tamil, Telugu, Kannada, Malayalam (script fallbacks) | SIL Open Font License 1.1 | Google Fonts / notofonts (see craft-fonts) |

The central catalog also contains Adobe-authored Source Sans 3 and Source Serif 4.
FigStrike filters both families from every build in accordance with the upstream asset policy.

egui's default fonts (compiled into the `egui`/`epaint` crates) keep their own licences (OFL / Apache-2.0 / Ubuntu Font Licence); see those crates.

## egui dependency font icons

| Asset | Author | Source | Licence | Use |
|---|---|---|---|---|
| `epaint_default_fonts::EGUI_ICONS`, `epaint_default_fonts::EMOJI_ICON` (dependency font inputs) | John Slegers | [egui 6d518fc7](https://github.com/storytold/egui/tree/6d518fc799681571963842f95b55a6b68431b15a/crates/epaint_default_fonts/fonts), [emoji-icon-font](https://github.com/jslegers/emoji-icon-font) | MIT (Copyright (c) 2014 John Slegers; full upstream text in `NOTICE`) | egui-icons.ttf is the five-glyph subset, included by default_fonts independently of monochrome_emoji_fonts; emoji-icon-font.ttf is the full monochrome fallback. Dependency assets unmodified here; no font file copied into this repository. |

## Arabic interface catalog

| Path | Contributor | Source | Licence | Review |
|---|---|---|---|---|
| `crates/ui-egui/locales/ar.toml` | @hussain-hz with OpenAI Codex (AI-assisted) | Original Arabic wording from FigCraft's English catalog and engine command labels; no proprietary localisation consulted | MIT OR Apache-2.0 | Draft; native-speaker review and maintainer approval pending |

## Code adapted from other projects

| Path | Author | Source | Licence | Notes |
|---|---|---|---|---|
| `crates/collab-net/src/portmap.rs`, `crates/collab-net/src/portmap/search.rs`, `crates/collab-net/src/portmap/text.rs` | @Jeremy8776 | Adapted from `veil-portmap`, the author's own code in the Veil project, which maps UDP ports for calls; changed here to map one TCP port for a private session | MIT OR Apache-2.0, offered here by its author under FigCraft's licence | The author owns the original and contributed this adaptation; no third-party code |
