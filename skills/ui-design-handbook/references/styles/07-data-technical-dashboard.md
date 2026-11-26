# 07 — Data / Technical Dashboard

Source: PDF page 35, printed page 29. The following profile is the supplied text, with unmapped bullets normalized.

UI DESIGN HANDBOOK
29
07
Data / Technical Dashboard
The visual language serves monitoring and analysis.
Prioritizes metrics, trends, comparisons, states and time ranges. Charts are content, not decoration,
and hierarchy should reveal what matters immediately.
VISUAL DNA
•
KPI strip
•
Charts with shared scales
•
Dense filters and ranges
•
Semantic color rules
•
Tables for exact values
TYPOGRAPHY
Inter or IBM Plex Sans with tabular numerals; monospace only for IDs or telemetry.
SPACING / GRID
4/8 px. Cards 16-24 px padding; tight rows with consistent chart gutters.
SHAPE / DEPTH
Low-radius cards, fine gridlines, crisp hover/focus states.
COMPOSITION
12/16-column dashboard, resizable panels, drill-down views, comparison regions.
A · Telemetry blue
#071426
#0D213A
#E6EEF5
#3B82F6
#22D3EE
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 15.8:1 · AAA
B · Carbon analytics
#161616
#262626
#F4F4F4
#1192E8
#6929C4
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 16.5:1 · AAA
Palette logic. Dark analytical surfaces reduce non-data noise; categorical accents should remain semantically
controlled. Palette B uses colors documented in Carbon’s data-visualization palette. [S6][S1]
BEST FIT
Analytics, observability, finance, IoT, business intelligence.
WATCH FOR
Do not use many colors without a semantic map; keep units, axes and legends explicit.
Reference: Fig. 1/3


## Original visual example

![Data / Technical Dashboard](../../assets/source-pages/page-036.webp)

## Runnable interpretation

[Open the HTML example](../../assets/examples/07-data-technical-dashboard.html)

The HTML is an authored application of the profile, not a pixel-perfect copy. Its additional tokens, content and interaction choices are identified as implementation decisions. Palette B changes mood while retaining this profile’s other rules.
