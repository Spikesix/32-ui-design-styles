# 17 — Bento / Modular

Source: PDF page 55, printed page 39. The following profile is the supplied text, with unmapped bullets normalized.

UI DESIGN HANDBOOK
39
17
Bento / Modular
Information is organized into unequal tiles.
Primarily a layout language. Large and small self-contained modules create a scannable, responsive
surface while expressing hierarchy through size.
VISUAL DNA
•
Unequal tile sizes
•
Consistent gaps
•
Clear card hierarchy
•
Self-contained modules
•
Responsive reflow
TYPOGRAPHY
Neutral sans with strong numeric or display treatment in key tiles.
SPACING / GRID
Gaps 8-16 px, tile padding 16-28, outer margins 20-48.
SHAPE / DEPTH
Radius 12-24 px with subtle borders/shadows; can be flat, glass or brutalist.
COMPOSITION
CSS Grid-style spans such as 1x1, 2x1 and 2x2; reflow to 1-2 columns on mobile.
A · Soft modular
#F7F8FA
#FFFFFF
#14171A
#4F46E5
#DDF7EF
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 16.9:1 · AAA
B · Warm modular
#FFF9F2
#FFFFFF
#2B2118
#E76F51
#E9C46A
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 15.1:1 · AAA
Palette logic. Bento is a layout language, not a fixed aesthetic. Both options therefore keep a quiet page background
and use card/module colors selectively so geometry remains the differentiator. [S1]
BEST FIT
Feature overviews, personal dashboards, OS-like home pages, portfolios.
WATCH FOR
Do not make every tile visually equal. Tile size must reflect content priority.
Reference: Fig. 1/4


## Original visual example

![Bento / Modular](../../assets/source-pages/page-056.webp)

## Runnable interpretation

[Open the HTML example](../../assets/examples/17-bento-modular.html)

The HTML is an authored application of the profile, not a pixel-perfect copy. Its additional tokens, content and interaction choices are identified as implementation decisions. Palette B changes mood while retaining this profile’s other rules.
