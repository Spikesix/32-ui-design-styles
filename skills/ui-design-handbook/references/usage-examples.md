# Worked uses

The following are plugin-authored applications of the supplied handbook. They supplement the exact source profiles without pretending to be quotations.

## 1. Create an editorial architecture page

**Request:** «Φτιάξε responsive σελίδα για αρχιτεκτονικό περιοδικό σε Editorial, παλέτα A.»

Read profile 02 and its original image (PDF 25–26). Use Warm paper exactly: background `#F5F0E8`, surface `#FFFCF7`, text `#22201E`, primary `#6C5B4A`, accent `#A28F72`. Choose a display serif and neutral sans body; use an 8/12-column editorial grid, 32–96 px margins and 48–120 px section spacing adapted to viewport. Use thin rules, near-square imagery, captions and asymmetric narrative composition. Keep article text directly on the canvas rather than putting every paragraph in a card. Mobile reorders the split feature into a readable story sequence. Test long titles and keyboard navigation.

**Runnable example:** [Editorial](../assets/examples/02-editorial-magazine.html). Token export: `python scripts/handbook.py tokens --style 02 --palette A --format css`. The exact palette is source data; a particular font fallback, grid split and article content are authored implementation choices.

## 2. Build an operations workspace

**Request:** «Θέλω admin για συνεργεία, πυκνό αλλά ευανάγνωστο.»

Choose Enterprise / Productivity (06) because frequent operational work needs a persistent shell, aligned dense information and contextual actions. Palette B uses the exact Carbon-inspired roles. Use a 4/8 px foundation, restrained elevation, explicit status labels, a table/master-detail workspace and clear permission states. On mobile choose column priority or horizontal table scrolling deliberately. Sorting, filtering, selection and loading/empty/error states belong in the actual implementation. A status swatch is not decoration.

**Runnable example:** [Enterprise](../assets/examples/06-enterprise-productivity.html). For comparison read Data / Technical Dashboard (07), which centers metrics, trends, scales and drill-down, rather than substituting attractive charts for a management workflow.

## 3. Make three genuinely different proposals

**Request:** «Δείξε Swiss, Luxury και Neubrutalism για το ίδιο προϊόν.»

Use the same product content, but produce three different compositions. Swiss (03): strict grid, grotesk type, numbered hierarchy, hard alignment and near-zero depth. Luxury (21): generous whitespace, editorial serif, narrative imagery, thin rules and restrained warm or metallic accent. Neubrutalism (19): bold display, thick black outlines, hard offset shadows, large controls and flat saturated color. Compare layout, density, spacing, typography, color, shape, depth, imagery, motion and state grammar; explicitly identify at least five changes between proposals. Do not generate one rounded-card layout with three recolored themes.

**Runnable starting points:** [Swiss](../assets/examples/03-swiss-international-modernist.html), [Luxury](../assets/examples/21-luxury-premium.html), [Neubrutalism](../assets/examples/19-neubrutalism.html). Their example content varies by source scenario; replace it with the same requested content for a controlled proposal comparison.

## 4. Repair glass without losing its character

**Request:** «Το glass dashboard δεν διαβάζεται πάνω στη φωτογραφία. Διόρθωσέ το.»

Read Glassmorphism (14), its image (PDF 50), and the accessibility risk table (PDF 17). Retain the selected source roles; strengthen panel tint/scrim, border and opaque text as needed. Check the composited surface against the actual photo, not only the nominal color pair. Limit blur and provide a solid fallback. Check focus over the worst background and provide reduced motion if the background moves. State the measured pairs and any untested variable imagery.

**Runnable example:** [Glass](../assets/examples/14-glassmorphism.html). Its fixed synthetic background is a teaching asset, not proof of contrast on the user's photographs.

## 5. Use Bento without confusing layout and style

**Request:** «Φτιάξε SaaS + Bento για προσωπικό workspace.»

Read profiles 05 and 17 plus chapter 13. SaaS supplies tokenized product hierarchy, actions, states and navigation; Bento supplies unequal self-contained tile spans and responsive reflow. Use card size to signal priority rather than making all tiles equal. Retain one palette and typography system. On narrow screens change spans and reading order rather than scaling the desktop. Build real useful empty/loading/error states.

## 6. Native request and dark mode

**Request:** «Μετέφερε το σχέδιο σε native iOS με dark mode.»

Read Apple Native (12). Use system controls, safe areas, adaptive semantic color APIs, Dynamic Type and native navigation conventions. Treat the five printed colors as approximations, not replacements for platform APIs. If current platform details are needed, verify official documentation. Do not describe the bundled HTML interpretation as a native app. For any other style, Palette B is only a mood variant unless the source explicitly calls it dark; design a real dark role mapping instead of assuming it.

## 7. Direct example retrieval

**Request:** «Δώσε μου λειτουργικό παράδειγμα Hand-drawn με παλέτα B.»

Run `python scripts/handbook.py example --style 25 --palette B --out sketch.html` and open the result. It is a self-contained file with source swatches, authored SVG illustration, responsive behavior and an interaction laboratory. When adapting it for a real product, remove the laboratory and preserve the intended handwriting-as-accent rule; body text stays readable.

## 8. Review without changing files

**Request:** «Έλεγξε το UI μου βάσει του οδηγού, χωρίς αλλαγές.»

Read the selected profile and review rubric, inspect the supplied implementation and report source-backed mismatches. Preserve the read-only scope. Distinguish measurements actually performed from future checks and do not claim production readiness based only on a screenshot.
