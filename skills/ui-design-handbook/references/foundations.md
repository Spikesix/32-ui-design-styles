# Foundations: chapters 1–9

Verbatim extracted source; see images for original layout.

## PDF page 5

UI DESIGN HANDBOOK
05
There is no universal authority that defines an exact number of UI styles. The field evolves
continuously, and common labels often mix three different ideas: visual aesthetics, complete design
systems and layout patterns. For practical learning, this handbook uses 32 archetypes that cover the
most useful and recognizable directions discussed in modern interface design.
Do not confuse these three categories
Visual style: the aesthetic language, such as Editorial, Brutalism or Luxury.
Design system: a complete framework of tokens, components and behavior, such as Material 3 or Fluent.
Layout pattern: a method of organizing content, such as Bento, sidebar or split screen. A Bento layout can
itself be minimal, brutalist, glass or monochrome.
A template does not become genuinely different by changing two or three colors. Distinction
appears when several variables move together: grid, density, spacing, typography, color, shape,
borders, depth, imagery, iconography, motion and interaction behavior.
The goal is to be able to look at a blank artboard and decide deliberately: What visual language fits
the product? Which variables must change? Which conventions must remain stable? Which
combinations create coherence rather than noise?
1. Introduction
What does “UI style” mean, and how many styles exist?

[Original page](../assets/source-pages/page-005.webp)

## PDF page 6

UI DESIGN HANDBOOK
06
The map is split into two balanced pages so the differences remain easy to scan rather than compressed into a dense
catalog.
#
Style
Primary differentiator
1
Minimal / Functional Minimalism
Function before decoration.
2
Editorial / Magazine
The interface behaves like a contemporary publication.
3
Swiss / International Modernist
Grid, typography and objective clarity.
4
Typographic / Type-first
Typography is the primary graphic system.
5
SaaS / Modern Product
The default language of contemporary digital products.
6
Enterprise / Productivity
Information and work speed take priority.
7
Data / Technical Dashboard
The visual language serves monitoring and analysis.
8
Industrial / Control Panel
System state and recognition must be immediate.
9
Developer / Terminal
Text-first, command-oriented and technical.
10
Material 3
A tokenized, component-based and expressive design system.
11
Fluent / Windows-like
Depth, materials and productivity with platform awareness.
12
Apple Native / Platform-native
The interface feels native to the operating system.
13
Flat Design
Flat color, little depth, clear graphic separation.
14
Glassmorphism
Translucent layers over a visually rich background.
15
Neumorphism / Soft UI
Controls appear to rise from the same surface.
16
Skeuomorphism
Digital elements imitate physical objects or materials.
Quick map of the 32 styles

[Original page](../assets/source-pages/page-006.webp)

## PDF page 7

UI DESIGN HANDBOOK
07
#
Style
Primary differentiator
17
Bento / Modular
Information is organized into unequal tiles.
18
Brutalism
Raw, direct and intentionally unpolished.
19
Neubrutalism
Brutalist structure with playful color and stronger friendliness.
20
Maximalism
Controlled visual abundance instead of reduction.
21
Luxury / Premium
Perceived value through space, type and controlled detail.
22
Dark Cinematic
An immersive dark stage where light creates hierarchy.
23
Organic / Humanist
Soft, natural and less mechanically geometric.
24
Illustration-led / Artistic
The illustration system becomes the brand language.
25
Hand-drawn / Sketch
Intentional human imperfection.
26
Playful / Toy-like
Friendly, vivid and highly responsive.
27
Geometric / Memphis
Shapes and patterns are the core visual vocabulary.
28
Retro / Vintage
Contemporary usability with a clearly chosen historical reference.
29
Y2K / Chrome
Late-1990s and early-2000s digital futurism reinterpreted.
30
Cyberpunk / Neon Sci-fi
Dark technical interfaces with selective neon signals.
31
Spatial / 3D UI
Depth, perspective and 3D objects are part of the interaction model.
32
Monochrome
Hierarchy without dependence on multiple colors.
Quick map · continued

[Original page](../assets/source-pages/page-007.webp)

## PDF page 8

UI DESIGN HANDBOOK
08
1. Layout / grid
Columns, margins, key lines, card structure, sidebars, split areas and full-bleed
regions.
2. Density
How much information fits in one viewport. Enterprise and terminal UIs are
dense; luxury and editorial interfaces are usually sparse.
3. Spacing
The rhythm of gaps: 4/8 px scales, large editorial whitespace, tight data rows or
deliberately asymmetric spacing.
4. Typography
Family, size, weight, leading, tracking, casing, line length and how strongly type
participates in branding.
5. Color system
Neutral surfaces, brand accent, semantic states, light/dark roles and contrast.
6. Shape language
Radius, pills, circles, clipped corners, irregular blobs or hard rectangles.
7. Borders and depth
Dividers, outlines, shadows, blur, glass, inset states and z-axis hierarchy.
8. Imagery and illustration
Photography, screenshots, 3D renders, diagrams, icons and custom illustration
systems.
9. Motion
Timing, easing, continuity, feedback, parallax, state transitions and
reduced-motion behavior.
10. Interaction grammar
How hover, focus, pressed, selected, disabled, error, success and loading states
communicate behavior.
Tokens convert raw decisions such as #6750A4, 16px or a shadow into semantic roles such as
color.action.primary, space.4 and radius.card. This makes a design scalable across themes,
platforms and component variants.
Rule
Define a small token set before building many components. If every component has its own values, you do not
have a design system; you have a collection of exceptions.
2. Anatomy of visual language
2.1 The 10 design knobs
2.2 Design tokens: from values to a system

[Original page](../assets/source-pages/page-008.webp)

## PDF page 9

UI DESIGN HANDBOOK
09
A functional palette uses roles: background, surface, primary text, secondary text, border/divider,
brand/action, success, warning, danger and info. Raw colors can change between light and dark
themes while the semantic role stays constant.
Role
Purpose
Design note
Background
Page canvas
Low visual intensity
Surface
Cards and panels
Related to, but separable from, background
Primary text
Main content
High contrast
Secondary text
Metadata
Muted but still clearly readable
Brand/action
CTA and selected states
Use consistently
Semantic
Success, warning, error, info
Meaning first; never decoration only
For WCAG 2.2 Level AA, normal text generally needs a contrast ratio of at least 4.5:1 and large text
at least 3:1. User-interface components and graphical objects that convey meaning also require
sufficient non-text contrast. Target size and spacing matter as well.
Do not use color as the only carrier of meaning
Selected, error and success states should also be recognizable through an icon, label, shape, border or other
redundant cue.
In the style profiles, every palette is normalized into five semantic roles in the same order: BG ·
Surface · Text · Primary · Accent. Each style now includes two palette options so you can change
mood without accidentally changing the style itself. The printed contrast value is the calculated
WCAG contrast ratio of Text on BG; primary and accent colors are not automatically assumed to be
text backgrounds.
Evidence rule
Where an official system exists (Material 3, Fluent, Apple, Carbon), the palette logic follows its documented
color roles/tokens. Historical styles such as Swiss and Memphis are supported by museum references. For
styles with no canonical color standard, the palettes are explicitly treated as reference constructions and
validated for readable foreground/background contrast rather than presented as historical facts.
•
Choose a neutral base with enough tonal steps.
•
Choose one primary brand family and, if needed, one secondary accent.
•
Create semantic success/warning/error/info families that do not conflict with brand meaning.
•
Build light and dark variants by role, not by simply inverting colors.
3. Color systems and contrast
3.1 Do not start with five random hex values
3.2 Accessibility contrast
3.3 A practical palette workflow

[Original page](../assets/source-pages/page-009.webp)

## PDF page 10

UI DESIGN HANDBOOK
10
Typography creates hierarchy before color or decoration is added. Mature systems define
role-based scales rather than choosing a new font size for each screen.
Role
Typical web starting range
Purpose
Display
48-80 px
Hero or statement
H1
36-56 px
Page title
H2
28-40 px
Major section
H3
20-28 px
Subsection or card group
Body
15-18 px
Continuous reading
UI body
13-16 px
Controls and data
Label
11-14 px
Metadata and compact controls
These are ranges, not standards. A useful body-text starting point is roughly 45-75 characters per
line with line-height around 1.4-1.7, followed by testing in the real viewport and font.
•
One family with several weights is the safest product-UI baseline.
•
Display serif + neutral sans produces an editorial or luxury character.
•
Monospace + sans works well in developer and data products when monospace is limited to code, IDs and telemetry.
•
Handwritten and highly decorative faces are accents, not default body fonts.
•
Platform-native products should respect text scaling and system legibility conventions.
4. Typography as visual language
4.1 Roles, not arbitrary sizes
4.2 Font pairing

[Original page](../assets/source-pages/page-010.webp)

## PDF page 11

UI DESIGN HANDBOOK
11
A spacing scale reduces arbitrary decisions and makes components easier to compose. A common
practical scale is based on 4 or 8 px steps, with intermediate values only when typography or
optical alignment requires them.
Token
Example
Typical use
space.1
4 px
Icon gaps, dense UI
space.2
8 px
Micro spacing
space.3
12 px
Compact component padding
space.4
16 px
Standard control/card padding
space.6
24 px
Groups and card gaps
space.8
32 px
Major groups
space.12
48 px
Section separation
space.16
64 px
Large editorial/marketing rhythm
The grid is infrastructure for alignment. Editorial, organic and maximalist pages can appear
free-form while still following hidden columns and key lines underneath. Typical responsive
systems may use 4 columns on mobile, 8 on tablet and 12 or 16 on wider screens.
•
Low density: luxury, editorial and cinematic - more space per element.
•
Medium density: SaaS, Material and Fluent - balance of scanability and efficiency.
•
High density: enterprise, data and terminal - compact rows, panels and tools.
•
Density should follow task frequency and user expertise, not personal taste.
5. Spacing, grids and density
5.1 4 px and 8 px systems
5.2 Grids do not require rectangular layouts
5.3 Density

[Original page](../assets/source-pages/page-011.webp)

## PDF page 12

UI DESIGN HANDBOOK
12
Corner radius and depth instantly change personality. Roughly 0-4 px feels stricter or more
technical; 8-16 px reads as modern product UI; 20-32+ px feels softer, more playful or glass-like.
These are signals, not laws. Consistency matters more than the exact number.
Signal
Tends to communicate
Typical use
Square / 0-4 px
Technical, editorial, brutalist
Tables, industrial UI, Swiss layouts
8-16 px
Contemporary product
SaaS, Material, enterprise
20-32+ px
Soft, playful, glass
Consumer UI, glass, toy-like
Hard shadow
Graphic / neo-brutalist
Cards, CTAs, stickers
Soft shadow
Elevation / soft surface
Dialogs, transient layers
Blur / translucency
Material and depth
Glass, Fluent overlays
Visual assets should belong to the same language as the components. Define icon optical size, stroke
weight, corner treatment, filled/outline variants and selected state. Photography needs a consistent
crop, lighting and color-treatment logic. Illustration systems need a stable palette, line weight,
perspective, texture and character language.
Motion should explain what changed, where an element came from and whether an action
completed. Small UI feedback often starts around 120-200 ms, while larger spatial transitions may
need more time. Avoid animation that exists only to show off. Respect reduced-motion preferences
and provide static alternatives where parallax, 3D or large movement is used.
Dark mode is not an inverted light theme. It needs a new surface hierarchy, controlled luminance,
adjusted borders and shadows, restrained bright accents and a fresh contrast check. Semantic
tokens make this manageable because components switch roles instead of hard-coded colors.
6. Shape, borders and depth
6.1 Iconography, imagery and illustration systems
6.2 Motion, micro-interactions and reduced motion
6.3 Dark mode and theming

[Original page](../assets/source-pages/page-012.webp)

## PDF page 13

UI DESIGN HANDBOOK
13
Single column
Sidebar app
Split screen
Card grid
Bento
Dashboard
Editorial
Immersive hero
These patterns are independent from visual style. A dashboard can be Enterprise, Glass, Cyberpunk
or Monochrome. Choose the information architecture first; apply the visual language second.
Archetype
Primary goal
Common structure
Marketing / landing
Explain and convert
Hero, proof, features, CTA
Editorial / content
Read and discover
Article grid, long form, related content
E-commerce
Compare and purchase
Category, filters, product detail, cart
Dashboard
Monitor and act
KPIs, charts, filters, drill-down
Workspace / editor
Create or manipulate
Tools, canvas, inspector, command areas
Admin / enterprise
Manage entities
Nav, table/list, detail, forms
Social / feed
Consume and respond
Feed, composer, profiles, notifications
Portfolio
Express identity and work
Case studies, image-led sections, about/contact
7. Layouts for websites and apps
7.1 Eight foundational compositions
7.2 Page and product archetypes

[Original page](../assets/source-pages/page-013.webp)

## PDF page 14

UI DESIGN HANDBOOK
14
Pattern
Best when
Watch for
Top navigation
Few top-level destinations
Overflow and weak mobile scaling
Sidebar
Many product areas
Too many nested items
Bottom navigation
3-5 frequent mobile destinations
Do not overload with secondary actions
Tabs
Peer views inside one context
Avoid using tabs as deep navigation
Breadcrumbs
Deep hierarchical content
Not a substitute for primary navigation
Command palette
Expert/keyboard workflows
Needs discoverability and fallback UI
7.3 Information architecture and navigation patterns

[Original page](../assets/source-pages/page-014.webp)

## PDF page 15

UI DESIGN HANDBOOK
15
•
Forms: persistent labels, explicit required/optional state, helper text before errors, inline validation that does not
erase input, and a clear distinction between disabled and read-only.
•
Tables: stable column hierarchy, alignment by data type, sorting/filtering states, row selection, bulk actions, and
empty/loading/error behavior.
•
Search: query persistence, recent or suggested items where useful, a clear action, zero-result recovery and visible
active filters.
•
Pagination vs infinite scroll: pagination supports orientation and returning to a known point; infinite scroll fits
exploration only when loading and recovery are robust.
•
Empty states: explain why the area is empty and provide the next useful action when one exists.
•
Loading: use skeletons, spinners or progress indicators according to whether structure, waiting time or measurable
progress is known.
Production rule
A style is not production-ready until difficult states have been designed: empty, loading, error, permission
denied, offline, long text, small viewport, keyboard focus and destructive confirmation.
7.4 Forms, tables, search and other production patterns

[Original page](../assets/source-pages/page-015.webp)

## PDF page 16

UI DESIGN HANDBOOK
16
Responsive design is not “shrink the desktop.” Recompose priority, navigation, columns, density
and typography for the available space. Test both narrow and wide extremes, not only one desktop
and one phone.
•
Columns: 12/16 may become 8, then 4 or 1-2 content columns.
•
Navigation: top nav can become a drawer, rail or bottom navigation depending on context.
•
Typography: use fluid sizing for display text, but never shrink body text below functional legibility.
•
Spacing: gutters can reduce, while touch targets should not shrink proportionally.
•
Bento/cards: reflow and change spans rather than uniformly scaling.
•
Tables: choose horizontal scrolling, column priority, stacked detail or a dedicated mobile view.
•
Dialogs: desktop dialogs may become full-screen sheets.
•
Imagery: use art-directed crops rather than forcing one aspect ratio everywhere.
Mobile-first is useful for identifying the essential content and interaction. Desktop-first can be
rational for enterprise, engineering and data products where the core task requires a large
viewport. The important point is to design the transformation deliberately rather than treating one
viewport as a scaled copy of another.
Test longer labels, different date/number formats and languages that expand text substantially.
Avoid fixed-width labels and never split ordinary words in the middle just to preserve a layout. RTL
interfaces require direction-aware mirroring where appropriate, not merely right-aligned text;
directional icons may need mirroring while neutral symbols usually do not.
8. Responsive design
8.1 What changes at breakpoints
8.2 Mobile-first vs desktop-first
8.3 Content scaling, localization and RTL

[Original page](../assets/source-pages/page-016.webp)

## PDF page 17

UI DESIGN HANDBOOK
17
Visual style never overrides usability. Contrast, keyboard access, focus order, target size, text
resizing and clear state communication are baseline design responsibilities.
State
Must communicate
Default
What the control is and whether it is interactive
Hover
Pointer affordance without becoming the only cue
Focus
Strong visible keyboard focus
Pressed
Immediate action feedback
Selected
Persistent current state
Disabled
Unavailable without looking like normal text
Loading
Progress or temporary inability to interact
Success
Completion through more than color alone
Error
What failed, why if known, and how to recover
Style
Typical risk
Mitigation
Glassmorphism
Variable backgrounds and low contrast
Scrims, stronger surface tint, explicit borders
Neumorphism
Low non-text contrast
Borders, high-contrast focus and selected states
Luxury
Overly muted text
Use elegant spacing/type, not faint content
Dark cinematic
Halation and bright-on-black fatigue
Tonal darks, controlled highlights
Cyberpunk
Glow and dense decoration
Reserve neon for active/critical signals
Maximalism
Competing focal points
One dominant task per viewport
Hand-drawn
Decorative text harms reading
Keep handwriting to accents
Focus visibility
A keyboard focus indicator must remain visible and must not disappear behind sticky headers, overlays or
floating toolbars. Test real tab order, not only static screenshots.
9. Accessibility and states
9.1 Every interactive component needs states
9.2 Styles with elevated accessibility risk

[Original page](../assets/source-pages/page-017.webp)
