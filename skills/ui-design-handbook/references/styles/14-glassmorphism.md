# 14 — Glassmorphism

Source: PDF page 49, printed page 36. The following profile is the supplied text, with unmapped bullets normalized.

UI DESIGN HANDBOOK
36
14
Glassmorphism
Translucent layers over a visually rich background.
Relies on translucent panels, backdrop blur, highlight borders and strong separation between
layers. Glass is a surface treatment, not a layout strategy.
VISUAL DNA
•
Backdrop blur
•
Semi-transparent surfaces
•
Highlight borders
•
Layered depth
•
Colorful or photographic backdrop
TYPOGRAPHY
Clean sans-serif, usually medium weights so text survives variable backgrounds.
SPACING / GRID
8/16 px. Panels often need 16-28 px padding and strong separation.
SHAPE / DEPTH
Radius 16-28 px, light borders, selective inner/outer glow.
COMPOSITION
Floating panels over hero/media backgrounds, overlays and media controls.
A · Violet glass
#0B1026
#172554
#F4F7FF
#9B8CFF
#64D8CB
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 17.6:1 · AAA
B · Aurora glass
#071A1D
#12333A
#F2FFFF
#4DE2C5
#7AA7FF
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 17.5:1 · AAA
Palette logic. Glass needs a dark or chromatic field behind translucent layers, but readable text must remain opaque
enough to preserve contrast. The listed surface colors represent the underlying tint, not transparency itself. [S1]
BEST FIT
Music, media, premium dashboards, portfolio experiences, overlays.
WATCH FOR
Contrast is the primary risk. Add scrims/tints and never rely on blur alone.
Reference: Fig. 1/2


## Original visual example

![Glassmorphism](../../assets/source-pages/page-050.webp)

## Runnable interpretation

[Open the HTML example](../../assets/examples/14-glassmorphism.html)

The HTML is an authored application of the profile, not a pixel-perfect copy. Its additional tokens, content and interaction choices are identified as implementation decisions. Palette B changes mood while retaining this profile’s other rules.
