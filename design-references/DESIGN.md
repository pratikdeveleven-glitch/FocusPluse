---
name: Synthetica Study
colors:
  surface: '#0f131c'
  surface-dim: '#0f131c'
  surface-bright: '#353943'
  surface-container-lowest: '#0a0e17'
  surface-container-low: '#181b25'
  surface-container: '#1c1f29'
  surface-container-high: '#262a34'
  surface-container-highest: '#31353f'
  on-surface: '#dfe2ef'
  on-surface-variant: '#c7c4d7'
  inverse-surface: '#dfe2ef'
  inverse-on-surface: '#2c303a'
  outline: '#908fa0'
  outline-variant: '#464554'
  surface-tint: '#c0c1ff'
  primary: '#c0c1ff'
  on-primary: '#1000a9'
  primary-container: '#8083ff'
  on-primary-container: '#0d0096'
  inverse-primary: '#494bd6'
  secondary: '#d0bcff'
  on-secondary: '#3c0091'
  secondary-container: '#571bc1'
  on-secondary-container: '#c4abff'
  tertiary: '#4cd7f6'
  on-tertiary: '#003640'
  tertiary-container: '#009eb9'
  on-tertiary-container: '#002f38'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#e1e0ff'
  primary-fixed-dim: '#c0c1ff'
  on-primary-fixed: '#07006c'
  on-primary-fixed-variant: '#2f2ebe'
  secondary-fixed: '#e9ddff'
  secondary-fixed-dim: '#d0bcff'
  on-secondary-fixed: '#23005c'
  on-secondary-fixed-variant: '#5516be'
  tertiary-fixed: '#acedff'
  tertiary-fixed-dim: '#4cd7f6'
  on-tertiary-fixed: '#001f26'
  on-tertiary-fixed-variant: '#004e5c'
  background: '#0f131c'
  on-background: '#dfe2ef'
  surface-variant: '#31353f'
typography:
  headline-xl:
    fontFamily: Space Grotesk
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
  headline-xl-mobile:
    fontFamily: Space Grotesk
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
  headline-lg:
    fontFamily: Space Grotesk
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
  headline-lg-mobile:
    fontFamily: Space Grotesk
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-md:
    fontFamily: Space Grotesk
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-sm:
    fontFamily: Space Grotesk
    fontSize: 20px
    fontWeight: '500'
    lineHeight: 28px
  body-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 15px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 20px
  label-lg:
    fontFamily: JetBrains Mono
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
  label-md:
    fontFamily: JetBrains Mono
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
  label-sm:
    fontFamily: JetBrains Mono
    fontSize: 10px
    fontWeight: '400'
    lineHeight: 14px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  gutter: 1rem
  gutter-md: 1.5rem
  gutter-lg: 2rem
  margin: 1rem
  margin-md: 2rem
  margin-lg: 3rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 1rem
  space-lg: 1.5rem
  space-xl: 2.5rem
---

## Brand & Style

This design system establishes a high-octane "cyber-academic" aesthetic tailored for intense deep-work blocks, curriculum mastery, and daily behavioral momentum. Built to service ambitious self-learners, developers, and students, the visual language merges the technical precision of an IDE with the ambient allure of modern glassmorphism.

The emotional arc balances acute hyper-focus with rewarding sensory feedback. Translucent surfaces and deep obsidian grounds eliminate environmental eye fatigue, while vibrant bioluminescent accents (electric indigo, laser violet, neon cyan) transform mundane revision into an immersive, game-like cognitive flow. Micro-surfaces maintain high edge fidelity, giving the user the impression of operating a next-generation terminal for their own intellect.

## Colors

The palette operates strictly within dark mode to prioritize ocular endurance during long study cycles:

- **Primary (`#6366F1` - Electric Indigo):** Anchors primary calls to action, core session timers, active tab treatments, and foundational focus markers.
- **Secondary (`#8B5CF6` - Laser Violet):** Powers streak tracking, milestone badges, and secondary contextual transitions. Creates depth when blended with indigo.
- **Tertiary (`#06B6D4` - Cyber Cyan):** Reserved for live dynamic status signals, pulsing interval rings, completed state metrics, and micro-telemetry.
- **Neutral Canvas (`#090D16` - Deep Space Navy):** The absolute grounding canvas, tinted faintly cool to avoid lifeless absolute black.
- **Surface Elevation Steps:**
  - Base canvas: `#090D16`
  - Subtle elevated panel: `#0F172A` at 60% opacity with backdrop blur.
  - Interactive overlay: `#1E293B` at 70% opacity.
  - Border traces: `#38BDF8` at 12% to 20% opacity for precise holographic borders.

## Typography

The typographic hierarchy utilizes three purpose-built typefaces to construct a structured yet stimulating reading experience:

- **Display & Headlines (Space Grotesk):** Provides structured geometric energy with technical flair. Ideal for study block titles, daily sprint summaries, and dynamic routine transitions.
- **Interface & Body Text (Plus Jakarta Sans):** Selected for its clear readability and contemporary curves, offsetting the harder edges of the headline typeface during reading or long-form note reviews.
- **Labels, Telemetry & Timers (JetBrains Mono):** Drives Pomodoro counters, API sync indicators, SQLite payload statuses, streak analytics, and micro-metadata.

## Layout & Spacing

The system runs on a 12-column fluid grid on desktop and reflows into a single-column operational dashboard on mobile devices.

- **Desktop (1024px+):** 12 columns with `gutter-lg` (2rem) and `margin-lg` (3rem) outer margins. Permits a persistent companion sidebar for timer controls and daily agendas alongside an expandable main research and tracking workspace.
- **Tablet (768px - 1023px):** 8 columns with `gutter-md` (1.5rem) and `margin-md` (2rem) margins. Sidebar collapses to a docked or floating quick-access island.
- **Mobile (< 768px):** 4 columns (or single stack) with `gutter` (1rem) and `margin` (1rem) outer padding. Study controls, pulsing timers, and active cards snap full-width for single-thumb execution.
- **Spacing Cadence:** Vertical spacing follows an 8pt base grid (`space-xs` through `space-xl`), ensuring compact layouts for productivity data density while giving prominent widgets (like time trackers) sufficient spatial breathing room.

## Elevation & Depth

Visual hierarchy uses frosted glassmorphism anchored with crisp edge lights and colored volumetric glows:

- **Level 0 (Base):** Solid `#090D16`. Background features muted, sweeping gradients (soft 180px blur) of electric indigo and violet to create dynamic illumination behind cards.
- **Level 1 (Panels & Inactive Cards):** Surface `#0F172A` at 65% opacity, backdrop-filter blur of `16px`, and an ultra-thin 1px border colored `rgba(255, 255, 255, 0.08)`.
- **Level 2 (Active Focus Modules / Timers):** Surface `#1E293B` at 75% opacity, backdrop blur of `24px`, bordered by `rgba(99, 102, 241, 0.3)`. Subtly shadowed by a colored aura: `0 8px 32px -4px rgba(99, 102, 241, 0.25)`.
- **Level 3 (Modals & Sticky Overlays):** Surface `#0F172A` at 90% opacity, 32px blur, with high-definition cyan/indigo edge gradients (`rgba(6, 182, 212, 0.4)`) and `0 20px 48px rgba(0, 0, 0, 0.7)`.
- **Glow Accents:** Live indicators and pulsing timer rings cast a radial drop-shadow (`drop-shadow(0 0 12px rgba(6, 182, 212, 0.6))`) directly onto adjacent glass surfaces.

## Shapes

The design uses a refined rounded silhouette (`roundedness: 2`, `0.5rem` base, `1rem` on cards, and `1.5rem` on prominent interactive panels). This avoids the dated harshness of strictly brutalist rectangles while preserving the mechanical precision of an analytical terminal. Nested modules scale their radius proportionally to prevent outer-vs-inner corner clipping.

## Components

### Buttons
- **Primary:** Electric Indigo background (`#6366F1`) with white text, micro-glow `0 0 16px rgba(99, 102, 241, 0.4)`, ramping up scale to `1.02` on hover.
- **Secondary:** Semi-transparent glass (`rgba(255, 255, 255, 0.05)`) with an electric violet border (`rgba(139, 92, 246, 0.4)`), shifting to solid violet on press.
- **Ghost / Utility:** Monospaced JetBrains text with subtle hover background brightening and cyan underline pulse.

### Glassmorphism Cards & Study Modules
- Constructed with high-blur glass, a 1px border highlight on the top and left edges, and a darker boundary on the bottom to simulate light hitting a transparent polycarbonate lens. 
- Headers feature monospaced tags (`[ACTIVE_SESSION]`, `[DAILY_GOAL]`) aligned with bold Space Grotesk section titles.

### Pulsing Timer Rings & Status Indicators
- **Timer Ring:** SVG circular progress ring styled with a dual-color gradient (cyan into violet). Running state activates a rhythmic CSS glow pulse (0.8 to 1.0 scale opacity cycle over 3 seconds).
- **Status Dots:** 8px circles with an outer ping ring (`animate-ping`) colored Cyber Cyan for active SQLite sync / online focus mode, and muted amber for pause states.

### Progress Trackers & Streaks
- Habit tracks use segmented pill bars filled with vibrant cyan/indigo horizontal gradients.
- Streak counters feature glowing flame/lightning iconography backed by laser violet radial gradients, updating smoothly via localized number rolling transitions.

### Input Fields & Controls
- **Inputs:** Dark recessed containers (`rgba(9, 13, 22, 0.6)`) with inset subtle shadow, transitioning to a luminous 1px Indigo border when focused.
- **Checkboxes & Radios:** Sharp, custom square or circle controls with rounded-sm corners; upon selection, filled with an Indigo-to-Cyan linear gradient and centered check mark.

### Daily Routine Lists
- Row items separated by low-opacity border dividends. Hovering a routine item reveals an interactive glass highlight and exposes contextual quick-action buttons (Start Pomodoro, Push, Log Note).