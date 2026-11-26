# 08 — Industrial / Control Panel

Source: PDF page 37, printed page 30. The following profile is the supplied text, with unmapped bullets normalized.

UI DESIGN HANDBOOK
30
08
Industrial / Control Panel
System state and recognition must be immediate.
Borrows from HMI/SCADA logic: fixed control regions, obvious status, alarms, toggles and numeric
readouts. Precision and predictability are the aesthetic.
VISUAL DNA
•
Status lights with text labels
•
Large numeric readouts
•
Mode selectors
•
Hard panel grouping
•
Alarm hierarchy
TYPOGRAPHY
DIN-like sans, Roboto Condensed, IBM Plex Sans Condensed; monospace for telemetry.
SPACING / GRID
4 px base, compact controls, strict alignment; larger targets for touch HMIs.
SHAPE / DEPTH
Panel-like borders are acceptable; avoid decorative realism that reduces clarity.
COMPOSITION
Fixed control zones, status rail, schematic center, alarms/history panels.
A · Graphite status
#24282B
#343A3F
#E8EEF0
#39D353
#FF9F1C
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 12.7:1 · AAA
B · Safety signal
#1F2326
#2B3135
#F2F4F5
#FFD400
#00A3A3
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 14.3:1 · AAA
Palette logic. Industrial UI needs strong state recognition. Dark neutral hardware-like surfaces let green,
amber/yellow and other signals remain reserved for actual status. Never rely on color alone for alarms. [S1]
BEST FIT
Industrial equipment, building systems, lab tools, embedded displays.
WATCH FOR
Color should encode state, not decoration. Critical alarms need text/shape/sound in addition to color.
Reference: Fig. 1/3


## Original visual example

![Industrial / Control Panel](../../assets/source-pages/page-038.webp)

## Runnable interpretation

[Open the HTML example](../../assets/examples/08-industrial-control-panel.html)

The HTML is an authored application of the profile, not a pixel-perfect copy. Its additional tokens, content and interaction choices are identified as implementation decisions. Palette B changes mood while retaining this profile’s other rules.
