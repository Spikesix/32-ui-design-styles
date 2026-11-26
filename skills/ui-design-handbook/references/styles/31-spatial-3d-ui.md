# 31 — Spatial / 3D UI

Source: PDF page 83, printed page 53. The following profile is the supplied text, with unmapped bullets normalized.

UI DESIGN HANDBOOK
53
31
Spatial / 3D UI
Depth, perspective and 3D objects are part of the interaction model.
3D assets, parallax, lighting, camera motion or spatial placement create real depth rather than
simply placing a render in a hero.
VISUAL DNA
•
3D objects as content
•
Layered depth planes
•
Consistent lighting
•
Parallax and perspective
•
Spatial navigation cues
TYPOGRAPHY
Neutral sans so typography does not compete with 3D content; labels should remain stable
and crisp.
SPACING / GRID
Generous 24-64 px gaps; keep 2D controls clear of moving 3D backgrounds.
SHAPE / DEPTH
Realistic or soft shadows, depth cues and floating panels.
COMPOSITION
3D hero, product configurator, spatial canvas and mixed 2D/3D control docks.
A · Cool spatial
#F6F8FC
#FFFFFF
#1E293B
#6F7CFF
#AAB7CE
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 13.8:1 · AAA
B · Deep spatial
#0B1020
#172033
#F3F6FF
#7AA2FF
#B88CFF
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 17.5:1 · AAA
Palette logic. 3D scenes already contain complex lighting and color, so the 2D UI benefits from restrained neutrals
plus one spatial accent family. Both options keep overlays readable over rendered content. [S1]
BEST FIT
Product configurators, architecture, XR, games, premium product sites.
WATCH FOR
Performance and motion sickness are real constraints. Provide reduced-motion and static fallbacks.
Reference: Fig. 1


## Original visual example

![Spatial / 3D UI](../../assets/source-pages/page-084.webp)

## Runnable interpretation

[Open the HTML example](../../assets/examples/31-spatial-3d-ui.html)

The HTML is an authored application of the profile, not a pixel-perfect copy. Its additional tokens, content and interaction choices are identified as implementation decisions. Palette B changes mood while retaining this profile’s other rules.
