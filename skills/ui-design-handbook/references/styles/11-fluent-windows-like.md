# 11 — Fluent / Windows-like

Source: PDF page 43, printed page 33. The following profile is the supplied text, with unmapped bullets normalized.

UI DESIGN HANDBOOK
33
11
Fluent / Windows-like
Depth, materials and productivity with platform awareness.
Fluent uses neutral/shared/brand palettes, semantic tokens, a 4 px spacing ramp, elevation and
materials such as solid, acrylic, mica and smoke.
VISUAL DNA
•
System typography
•
4 px spacing foundation
•
Acrylic/Mica when hierarchy benefits
•
Subtle elevation
•
Semantic tokens and high-contrast support
TYPOGRAPHY
Segoe UI or a native system stack. Web body around 14 px with a clear type ramp and
sentence case.
SPACING / GRID
Global 4 px spacing ramp with responsive gutters and regions.
SHAPE / DEPTH
Medium radius, soft shadows, acrylic mainly for transient layers.
COMPOSITION
Command bars, navigation rails, pane layouts, dialogs, contextual surfaces.
A · Fluent light
#F5F5F5
#FFFFFF
#242424
#0F6CBD
#D6E4FF
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 14.2:1 · AAA
B · Fluent dark
#1F1F1F
#292929
#FFFFFF
#479EF5
#3A3A3A
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 16.5:1 · AAA
Palette logic. Fluent separates neutral, shared/status and brand palettes, then maps them through semantic tokens.
Both options keep neutrals dominant and brand color selective. [S2][S1]
BEST FIT
Windows apps, enterprise tools, Microsoft ecosystem, productivity web apps.
WATCH FOR
Blur and materials must not reduce contrast; do not place acrylic on every card.
Reference: Fig. 1/3


## Original visual example

![Fluent / Windows-like](../../assets/source-pages/page-044.webp)

## Runnable interpretation

[Open the HTML example](../../assets/examples/11-fluent-windows-like.html)

The HTML is an authored application of the profile, not a pixel-perfect copy. Its additional tokens, content and interaction choices are identified as implementation decisions. Palette B changes mood while retaining this profile’s other rules.
