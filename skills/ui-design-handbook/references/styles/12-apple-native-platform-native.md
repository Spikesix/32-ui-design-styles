# 12 — Apple Native / Platform-native

Source: PDF page 45, printed page 34. The following profile is the supplied text, with unmapped bullets normalized.

UI DESIGN HANDBOOK
34
12
Apple Native / Platform-native
The interface feels native to the operating system.
Uses system components, safe areas, Dynamic Type, native navigation and restrained brand color.
Behavior and conventions matter more than visual imitation.
VISUAL DNA
•
System typography and symbols
•
Platform navigation patterns
•
Minimal chrome
•
Adaptive colors/materials
•
Strong content focus
TYPOGRAPHY
SF Pro on Apple platforms or the system font. Custom display type should not break
Dynamic Type or legibility.
SPACING / GRID
Use safe areas and adaptive platform margins instead of fixed pixel recreation.
SHAPE / DEPTH
System-like rounded controls and platform materials when appropriate.
COMPOSITION
Tab/navigation stacks, sheets, toolbars and content-first lists.
A · Apple light
#F5F5F7
#FFFFFF
#1D1D1F
#007AFF
#8E8E93
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 15.5:1 · AAA
B · Apple dark
#000000
#1C1C1E
#F2F2F7
#0A84FF
#8E8E93
BG · SURFACE · TEXT · PRIMARY · ACCENT
Text/BG 18.8:1 · AAA
Palette logic. Apple recommends semantic, adaptive system colors and judicious accent use. These swatches are
reference approximations; production apps should use platform color APIs rather than fixed values. [S4][S1]
BEST FIT
Native iOS, iPadOS and macOS products that value familiarity.
WATCH FOR
Do not copy iOS visuals onto the web without reason. Native style is behavior and convention, not just
rounded cards.
Reference: Fig. 1/3


## Original visual example

![Apple Native / Platform-native](../../assets/source-pages/page-046.webp)

## Runnable interpretation

[Open the HTML example](../../assets/examples/12-apple-native-platform-native.html)

The HTML is an authored application of the profile, not a pixel-perfect copy. Its additional tokens, content and interaction choices are identified as implementation decisions. Palette B changes mood while retaining this profile’s other rules.
