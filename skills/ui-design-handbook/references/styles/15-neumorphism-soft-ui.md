# 15 — Neumorphism / Soft UI

Source: PDF page 51, printed page 37. The following profile is the supplied text, with unmapped bullets normalized.

UI DESIGN HANDBOOK
37
15
Neumorphism / Soft UI
Controls appear to rise from the same surface.
Uses very similar background/surface colors plus paired light and dark shadows to create raised or
inset controls.
VISUAL DNA
•
Single-tone surface
•
Paired soft shadows
•
Rounded geometry
•
Low visual contrast
•
Tactile raised/inset states
TYPOGRAPHY
Simple sans with medium weights; typography must provide contrast that surfaces do not.
SPACING / GRID
8/16 px with enough breathing room for shadows to read.
SHAPE / DEPTH
Radius 12-24 px, long soft shadows, inset inputs.
COMPOSITION
Centered control surfaces, stacked groups, large tactile controls.
A · Cool soft UI
#E9EEF5
#F5F8FC
#243247
#2E6CF6
#C7D0DC
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 11.1:1 · AAA
B · Warm clay UI
#ECE7E1
#F7F3EE
#3A332D
#B7794A
#D5CDC4
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 10.1:1 · AAA
Palette logic. Classic neumorphism often fails because text and controls are too close in luminance. These versions
keep the soft same-family surfaces while deliberately using darker text and a distinct action color. [S1]
BEST FIT
Small focused tools, calculators, audio controls, concept interfaces.
WATCH FOR
High accessibility risk from low non-text contrast; production UI needs explicit borders and states.
Reference: Fig. 1/4


## Original visual example

![Neumorphism / Soft UI](../../assets/source-pages/page-052.webp)

## Runnable interpretation

[Open the HTML example](../../assets/examples/15-neumorphism-soft-ui.html)

The HTML is an authored application of the profile, not a pixel-perfect copy. Its additional tokens, content and interaction choices are identified as implementation decisions. Palette B changes mood while retaining this profile’s other rules.
