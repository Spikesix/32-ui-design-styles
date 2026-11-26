# 32 UI Design Styles

**32 visual directions. 64 palettes. One practical design reference.**

Created by **[Spikesix](https://github.com/Spikesix)**.

A self-contained UI design handbook for people and coding agents. Explore complete style profiles, compare visual directions, export design tokens, and start from runnable HTML examples instead of a palette swap.

Packaged as an **agent skill inside a plugin**. Everything runs locally; no API key, account connection, external server, package installation, or runtime dependency is required. The optional command-line helper uses Python 3.9+.

![The searchable gallery with original visual references](assets/gallery-preview.webp)

## What's included

| Resource | Contents |
| --- | --- |
| Design profiles | 32 styles covering layout, density, spacing, typography, color, shape, depth, imagery, motion and interaction |
| Color palettes | Two five-role palettes per style: background, surface, text, primary and accent |
| Working examples | 32 standalone HTML examples with palette switching, responsive layouts and component states |
| Searchable gallery | Browse styles by name or number and open either palette |
| Source references | 94 rendered handbook pages, extracted text, source links and provenance |
| Agent workflow | Style selection, implementation, comparison and review guidance in `SKILL.md` |
| Offline CLI | List profiles, export CSS/JSON tokens, generate HTML and measure contrast |

## Quick start

```sh
git clone https://github.com/Spikesix/32-ui-design-styles.git
cd 32-ui-design-styles
```

**Browse the examples:** open [`skills/ui-design-handbook/assets/examples/index.html`](skills/ui-design-handbook/assets/examples/index.html) in your browser after downloading or cloning the repository. GitHub's file view displays HTML source; the examples run from your local copy.

**Read a profile:** start with the [style index](skills/ui-design-handbook/references/style-index.md), [choosing a style](skills/ui-design-handbook/references/choosing-a-style.md), or the [comparison matrix](skills/ui-design-handbook/references/comparison-matrix.md).

**Use with a coding agent:** follow [installation](docs/INSTALLATION.md). The skill's technical name remains `ui-design-handbook`; the public project name is **32 UI Design Styles**.

## Use the offline helper

Run these commands from the repository root. On systems where Python is named `python3`, use that instead of `python`.

```sh
# Browse the catalog
python skills/ui-design-handbook/scripts/handbook.py list

# Read the Editorial profile
python skills/ui-design-handbook/scripts/handbook.py profile --style editorial

# Export exact source colors and separate authored implementation tokens
python skills/ui-design-handbook/scripts/handbook.py tokens --style 02 --palette A --format css
python skills/ui-design-handbook/scripts/handbook.py tokens --style 02 --palette B --format json

# Generate a self-contained example; existing files are never overwritten
python skills/ui-design-handbook/scripts/handbook.py example --style 25 --palette B --out sketch.html

# Check one foreground/background pair
python skills/ui-design-handbook/scripts/handbook.py contrast --foreground '#22201E' --background '#F5F0E8'
```

The five palette roles are source values. Additional fonts, spacing, radii, on-action colors and interaction recipes are identified as authored implementation choices.

## Use it with an agent

After installing the skill, try:

```text
Use $ui-design-handbook to create a responsive Editorial landing page
with palette A, the exact source colors and complete interaction states.
```

```text
Use $ui-design-handbook to compare Swiss, Luxury and Neubrutalism for
the same product. Explain the layout, typography and interaction differences.
```

```text
Use $ui-design-handbook to review this interface against the Glassmorphism
profile. Report concrete issues before changing any files.
```

The skill works with your project's stack. The bundled examples are plain HTML, CSS and JavaScript; they do not require React, a build system or external fonts.

## The 32 styles

| # | Style | Profile |
| --- | --- | --- |
| 01 | Minimal / Functional Minimalism | [Read](skills/ui-design-handbook/references/styles/01-minimal-functional-minimalism.md) |
| 02 | Editorial / Magazine | [Read](skills/ui-design-handbook/references/styles/02-editorial-magazine.md) |
| 03 | Swiss / International Modernist | [Read](skills/ui-design-handbook/references/styles/03-swiss-international-modernist.md) |
| 04 | Typographic / Type-first | [Read](skills/ui-design-handbook/references/styles/04-typographic-type-first.md) |
| 05 | SaaS / Modern Product | [Read](skills/ui-design-handbook/references/styles/05-saas-modern-product.md) |
| 06 | Enterprise / Productivity | [Read](skills/ui-design-handbook/references/styles/06-enterprise-productivity.md) |
| 07 | Data / Technical Dashboard | [Read](skills/ui-design-handbook/references/styles/07-data-technical-dashboard.md) |
| 08 | Industrial / Control Panel | [Read](skills/ui-design-handbook/references/styles/08-industrial-control-panel.md) |
| 09 | Developer / Terminal | [Read](skills/ui-design-handbook/references/styles/09-developer-terminal.md) |
| 10 | Material 3 | [Read](skills/ui-design-handbook/references/styles/10-material-3.md) |
| 11 | Fluent / Windows-like | [Read](skills/ui-design-handbook/references/styles/11-fluent-windows-like.md) |
| 12 | Apple Native / Platform-native | [Read](skills/ui-design-handbook/references/styles/12-apple-native-platform-native.md) |
| 13 | Flat Design | [Read](skills/ui-design-handbook/references/styles/13-flat-design.md) |
| 14 | Glassmorphism | [Read](skills/ui-design-handbook/references/styles/14-glassmorphism.md) |
| 15 | Neumorphism / Soft UI | [Read](skills/ui-design-handbook/references/styles/15-neumorphism-soft-ui.md) |
| 16 | Skeuomorphism | [Read](skills/ui-design-handbook/references/styles/16-skeuomorphism.md) |
| 17 | Bento / Modular | [Read](skills/ui-design-handbook/references/styles/17-bento-modular.md) |
| 18 | Brutalism | [Read](skills/ui-design-handbook/references/styles/18-brutalism.md) |
| 19 | Neubrutalism | [Read](skills/ui-design-handbook/references/styles/19-neubrutalism.md) |
| 20 | Maximalism | [Read](skills/ui-design-handbook/references/styles/20-maximalism.md) |
| 21 | Luxury / Premium | [Read](skills/ui-design-handbook/references/styles/21-luxury-premium.md) |
| 22 | Dark Cinematic | [Read](skills/ui-design-handbook/references/styles/22-dark-cinematic.md) |
| 23 | Organic / Humanist | [Read](skills/ui-design-handbook/references/styles/23-organic-humanist.md) |
| 24 | Illustration-led / Artistic | [Read](skills/ui-design-handbook/references/styles/24-illustration-led-artistic.md) |
| 25 | Hand-drawn / Sketch | [Read](skills/ui-design-handbook/references/styles/25-hand-drawn-sketch.md) |
| 26 | Playful / Toy-like | [Read](skills/ui-design-handbook/references/styles/26-playful-toy-like.md) |
| 27 | Geometric / Memphis | [Read](skills/ui-design-handbook/references/styles/27-geometric-memphis.md) |
| 28 | Retro / Vintage | [Read](skills/ui-design-handbook/references/styles/28-retro-vintage.md) |
| 29 | Y2K / Chrome | [Read](skills/ui-design-handbook/references/styles/29-y2k-chrome.md) |
| 30 | Cyberpunk / Neon Sci-fi | [Read](skills/ui-design-handbook/references/styles/30-cyberpunk-neon-sci-fi.md) |
| 31 | Spatial / 3D UI | [Read](skills/ui-design-handbook/references/styles/31-spatial-3d-ui.md) |
| 32 | Monochrome | [Read](skills/ui-design-handbook/references/styles/32-monochrome.md) |

## Repository layout

```text
32-ui-design-styles/
├── plugin.json                 Portable plugin manifest
├── README.md
├── LICENSE                     Free use, including commercial projects; no resale
├── CONTRIBUTING.md
├── CHANGELOG.md
├── assets/                     Plugin icon and gallery preview
├── docs/                       Installation, licensing and publication notes
├── scripts/                    Validation and reproducible ZIP packaging
└── skills/ui-design-handbook/
    ├── SKILL.md                Agent instructions
    ├── agents/openai.yaml      Skill presentation and invocation policy
    ├── references/             Profiles, catalog, handbook and review guidance
    ├── assets/examples/        Gallery and 32 standalone HTML examples
    ├── assets/source-pages/    94 metadata-free WebP page references
    └── scripts/handbook.py     Offline standard-library helper
```

## Validate and package

```sh
python scripts/validate.py
python scripts/package.py
```

Validation checks the manifest, local resource links, catalog, source palettes, helper behavior, embedded JavaScript syntax when Node.js is available, image metadata and publication hygiene. It does not fetch external links or contact a backend.

An optional [GitHub Actions template](docs/ci/README.md) is included for automated checks. It is not enabled in the initial publication.

Packaging produces `dist/ui-design-handbook-1.0.1.zip` and `dist/SHA256SUMS.txt`. The ZIP contains one plugin directory and includes the license. Archives are built locally and are excluded from Git. See [installation](docs/INSTALLATION.md) for the difference between the plugin ZIP and GitHub's source ZIP.

## Scope and source fidelity

The baseline is the supplied **UI Design Handbook, September 2026 English edition**. Its 32 archetypes form an educational map, not an exhaustive or official taxonomy. Original handbook text and images remain distinguishable from authored examples and tools; see [provenance](skills/ui-design-handbook/references/provenance.json) and [sources](skills/ui-design-handbook/references/sources-and-standards.md).

- Palette B is a mood variant; it is a dark theme only where the source explicitly says so.
- A contrast ratio for text on a background does not certify a whole palette or interface.
- HTML examples demonstrate design decisions; they are not official Material, Fluent or Apple component libraries.
- Historical validation results are preserved in [validation.json](skills/ui-design-handbook/references/validation.json). They describe the earlier checks recorded there; run the repository validator for the current source tree.

## License

**Free use, including commercial projects. No resale of this package.**

You may use, study and modify these resources, build and sell your own apps or websites with them, and share the package for free with its license. You may not sell the handbook, plugin, skill, example collection or modified versions as a reusable product, paid download or paid library. Your application outputs do not inherit this package's distribution restrictions.

This is a custom **source-available license**, not MIT or an OSI-approved open-source license. Read the [full license](LICENSE) and [practical examples](docs/LICENSING.md). Third-party names, trademarks and linked resources retain their respective rights; no endorsement is implied.

## Contributing

Corrections, clearer examples and reproducible bug reports are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). For the publication review and data-handling boundaries, see [PUBLICATION.md](docs/PUBLICATION.md).
