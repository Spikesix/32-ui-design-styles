---
name: ui-design-handbook
description: "Create, restyle, compare or review app and website interfaces using the supplied UI Design Handbook's 32 visual languages, exact palettes, typography, spacing, responsive rules and production states. Use for handbook-based UI work or when this plugin is invoked; apply the selected profile to real implementation and provide relevant examples."
---

# UI Design Handbook

Apply the supplied September 2026 English handbook as an operational design reference. The user expects its actual rules and examples to drive the result. Answer in the user's language; keep explanations concise while completing the requested artifact.

## Read the right source before acting

- Read [the style index](references/style-index.md) to resolve the requested style. Read its complete linked profile and inspect its original reference image before implementing. Each profile retains source wording, both palettes, source page locations and a runnable HTML example. Do not infer the profile from its name alone.
- For a new design, read [foundations](references/foundations.md), [choosing a style](references/choosing-a-style.md), [production workflow](references/production-workflow.md) and [final review](references/glossary-and-final-review.md). Reuse these within a session rather than rereading them.
- For comparisons, also read [the comparison matrix](references/comparison-matrix.md). Treat its density/depth ratings as heuristics. The detailed profile's concrete shape/depth instructions resolve apparent simplifications in that matrix.
- For visual examples, use [the atlas](references/visual-atlas.md), the selected profile's image and [the example gallery](assets/examples/index.html). Examples are immediately usable HTML starting points, not official component libraries or pixel-perfect specifications.
- [The complete handbook](references/full-handbook.md) preserves all 94 physical pages in reading order, including original page images. [Raw page text](references/source-pages.json) preserves unnormalized extraction; [provenance](references/provenance.json) identifies extraction and authored additions. Use the original page image to resolve table ordering, symbols or image-only content.
- [Sources and standards](references/sources-and-standards.md) retains the original nine source links. The handbook is the supplied baseline; if the user asks for current platform behavior or standards, consult official documentation and distinguish a current update from the handbook's wording.

## Choose a direction from the actual job

Use information already provided about the main task, information density, user expertise, brand expression, platform, dominant content and accessibility pressure. Ask only for a missing decision that materially affects the result; otherwise state a reasonable assumption and proceed.

Follow the handbook's sequence: task → information architecture → density → platform → visual language → components → motion. Distinguish visual aesthetics (Editorial, Luxury), complete design systems (Material 3, Fluent) and layout patterns (Bento, sidebar). The 32 archetypes are this handbook's educational map, not an exhaustive or universally official taxonomy.

When choosing a style, give a short reason grounded in the task. For mixed styles, use the combinations in chapter 13. Name each contribution and retain one coherent system; do not average all visual properties into generic cards. Keep an explicitly requested style unless a concrete usability issue requires a focused correction.

## Apply the complete selected profile

Create a brief design contract using the profile's ten design knobs: layout/grid, density, spacing, typography, color, shape, borders/depth, imagery, motion and interaction grammar. Include real content and page structure. Do not use a palette swap as the whole design. When producing genuinely different templates, change at least five of these knobs and show which changed, as required by chapter 11.

Use the profile's actual typography suggestions, spacing ranges, geometry, depth, composition, fit and risks. Numeric ranges are practical starting points, not mandatory universal standards. The originals and profile language take precedence over implementation defaults in the examples. Do not insert rounded cards, Inter, gradients, blur or shadows automatically. Read [common mistakes](references/common-mistakes.md) when restyling a generic template.

### Palette and token fidelity

- Read [the catalog](references/catalog.json) for machine-readable source values. Each style has exactly two original options in this fixed role order: **BG, Surface, Text, Primary, Accent**. Preserve the selected five hex values and their meanings. Palette A/B changes mood while keeping the same visual language. B is not automatically a dark theme; only the source identifies light/dark pairs where intended.
- Define semantic roles before multiplying components: background, surface, primary/secondary text, borders, action, success, warning, danger and info; also type, spacing, radius, border, shadow and motion tokens. Additional values needed for a real component must be identified as implementation decisions. Do not falsely attribute them to the handbook.
- A primary or accent swatch may fail as a background for the text swatch. Compute the actual foreground/background combinations, choose a suitable on-action token, and check focus and non-text contrast. The printed AAA Text/BG ratio does not certify an entire palette, component or UI.
- Material 3 uses semantic roles, type roles, state layers, shape and adaptive components. Fluent uses neutral/shared/brand tokens, a 4 px ramp and selective materials. Native Apple work uses platform controls, adaptive semantic APIs, safe areas and text scaling; the handbook's fixed swatches are reference approximations. Do not claim that a generic HTML mockup implements all native behavior.
- Dark mode needs its own role mapping, surface hierarchy, controlled luminance and contrast checks. Do not merely invert colors or relabel Palette B as dark.

## Implement for real content and interaction

Work in the user's existing stack and codebase. Preserve relevant existing conventions. A request to create or fix UI authorizes implementation; do not stop after a moodboard, plan or token list. A request only to compare or explain does not authorize unrelated code changes. Use available host artifact tools when appropriate, without assuming unavailable apps or servers.

For HTML starting points use `python scripts/handbook.py example --style 02 --palette A --out <output.html>` or open a bundled example. Replace illustrative content with the user's content. These examples deliberately vary layouts and all ten design knobs across the catalog, but remain interpretations. The shared interaction lab is pedagogical; do not copy its teaching controls into a product unless requested.

Build the component core appropriate to the task. Before calling a full template complete, chapter 14 expects primary/secondary/tertiary buttons, input, select, checkbox/radio/switch, tabs, navigation, card/panel, list or table row, modal/sheet, tooltip, toast/alert, empty/loading/error/disabled/focus and destructive confirmation. Match the scope: a small requested edit need not rebuild an unrelated component library.

Every interactive control needs clear relevant default, hover, keyboard focus, pressed, selected, disabled, loading, success and error behavior. Design empty, permission-denied, offline, long-content and small-viewport cases. Preserve input on validation failure. Use persistent labels, explicit required/optional fields, appropriate form errors and visible active filters. Tables need hierarchy, alignment, sorting/filtering/selection as relevant; charts need real units, axes and legends. Use actual data for analytical claims; illustrative example data is labeled as such.

Recompose responsive layouts: content priorities, navigation, column spans, density, display type, image crops and tables change deliberately. Do not uniformly shrink a desktop or enlarge a mobile mockup. Touch targets and readable body text do not shrink with the whole layout. Test narrow and wide screens, longer translations, text scaling and direction-aware RTL when relevant.

Keyboard operation and visible unobscured focus, sufficient contrast, redundant state cues, target sizes and reduced-motion alternatives are baseline requirements. Respect reduced-motion preferences for 3D, parallax, springs and large transitions. Contrast fixes must preserve the selected style's character. Avoid claiming full WCAG compliance from a ratio calculator or screenshot.

## Verify and deliver

Use [the review rubric](references/review-rubric.md). Verify the implemented output at a narrow and wide viewport, inspect real content and critical states, and exercise keyboard interaction when a browser is available. Report checks actually performed and any practical limitation. Keep verified facts separate from suggested or untested checks.

Explain briefly: chosen style and palette, the key changes that make it recognizable, and actual validation. Link the finished artifact or changed files and include a relevant visual/code example when asked. For a review, give concrete mismatches with source profile/page evidence, then fix them when requested. Preserve the user's requested format and language.

## Packaged helpers and examples

The helper uses Python's standard library and works offline; Python is needed only for these optional commands. Resolve paths relative to this skill's directory. Read the scripts if execution is unavailable and use the Markdown/JSON/HTML resources directly.

```text
python scripts/handbook.py list
python scripts/handbook.py profile --style editorial
python scripts/handbook.py tokens --style 02 --palette A --format css
python scripts/handbook.py tokens --style 02 --palette B --format json
python scripts/handbook.py example --style 02 --palette B --out editorial.html
python scripts/handbook.py contrast --foreground '#22201E' --background '#F5F0E8'
python scripts/handbook.py verify
```

For complete request-to-output walkthroughs, read [usage examples](references/usage-examples.md). The 32 profile-linked examples and gallery work directly in a browser without network access. Neither helper execution nor plugin installation means the user's application has automatically been modified.
