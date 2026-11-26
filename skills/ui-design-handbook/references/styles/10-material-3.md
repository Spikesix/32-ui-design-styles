# 10 — Material 3

Source: PDF page 41, printed page 32. The following profile is the supplied text, with unmapped bullets normalized.

UI DESIGN HANDBOOK
32
10
Material 3
A tokenized, component-based and expressive design system.
Material 3 is a complete design system with semantic color roles, type roles, shape scales,
component specifications and adaptive behavior.
VISUAL DNA
•
Semantic color roles
•
Display/headline/title/body/label roles
•
Shape scale from square to full
•
State layers and variants
•
Adaptive light/dark themes
TYPOGRAPHY
Roboto is the baseline, but brand fonts can replace roles. Work with semantic text styles,
not ad-hoc sizes.
SPACING / GRID
4 dp logic with component-specific padding and adaptive layouts.
SHAPE / DEPTH
Rounded shape scale, tonal surfaces and elevation only where needed.
COMPOSITION
Navigation bar/rail/drawer by width, cards, sheets, FABs and adaptive panes.
A · Baseline light
#F7F2FA
#E8DEF8
#1D1B20
#6750A4
#B3261E
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 15.5:1 · AAA
B · Baseline dark
#141218
#211F26
#E6E0E9
#D0BCFF
#F2B8B5
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 14.3:1 · AAA
Palette logic. These variants follow Material 3’s semantic role model: surface/on-surface, primary and error families.
Treat roles as the system; do not hard-code a hue to a component. [S3][S1]
BEST FIT
Android-first apps, cross-platform systems, products needing a mature component library.
WATCH FOR
Do not reduce Material to purple rounded cards; the value is the semantic system.
Reference: Fig. 1/3


## Original visual example

![Material 3](../../assets/source-pages/page-042.webp)

## Runnable interpretation

[Open the HTML example](../../assets/examples/10-material-3.html)

The HTML is an authored application of the profile, not a pixel-perfect copy. Its additional tokens, content and interaction choices are identified as implementation decisions. Palette B changes mood while retaining this profile’s other rules.
