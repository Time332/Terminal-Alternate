---
name: "ArtVault Labs — Swiss Architectural Archive"
description: "High-contrast monochrome Swiss editorial design system for ArtVault Labs, built on a sharp 0px architectural grid, Inter display/body typography, and JetBrains Mono technical metadata."
---

## Overview

ArtVault Labs is an independent design direction, 3D & CGI, and digital brand architecture studio based in Cape Town. The brand personality is **architectural, restrained, and tactile**—balancing raw material honesty with Swiss typographic rigor.

The system uses a **High-Contrast Monochrome Minimalism** aesthetic. Content and imagery take center stage inside a razor-sharp grid with zero ornamental corner rounding, disciplined uppercase micro-labels, and deliberate negative space. Both light ("Gallery Paper") and dark ("Obsidian Studio") modes are first-class, with dark mode serving as the signature studio presentation.

## Colors

The palette is strictly achromatic, letting photography, 3D renders, and procedural material studies carry all chromatic weight. High-contrast black and white surfaces anchor the hierarchy, supported by hairlines (`outline`) and muted technical grays. A single emerald signal (`success`) is reserved for live disk-sync and commit indicators.

- **Primary:** Pure ink (`#141414`) in light mode and crisp white (`#FFFFFF`) in dark mode for primary actions, active navigation states, and high-emphasis buttons.
- **Surface & Surface Container:** Warm gallery paper (`#F9F9F9`) paired with pure white cards (`#FFFFFF`) in light mode; deep obsidian (`#09090B`) paired with dark zinc cards (`#121215`) in dark mode.
- **Outline:** Crisp 1px hairlines (`#E2E2E2` light / `#242429` dark) that define the Swiss grid without drop shadows.

```yaml
colors:
  success: "#10B981"
  on-success: "#052E16"
  error: "#DC2626"
  on-error: "#FFFFFF"
  light:
    primary: "#141414"
    on-primary: "#FFFFFF"
    secondary: "#52525B"
    on-secondary: "#FFFFFF"
    surface: "#F9F9F9"
    on-surface: "#141414"
    surface-container: "#FFFFFF"
    on-surface-variant: "#6B6B6B"
    outline: "#E2E2E2"
  dark:
    primary: "#FFFFFF"
    on-primary: "#09090B"
    secondary: "#A1A1AA"
    on-secondary: "#09090B"
    surface: "#09090B"
    on-surface: "#F4F4F5"
    surface-container: "#121215"
    on-surface-variant: "#A1A1AA"
    outline: "#242429"
```

## Typography

A dual-family system pairs **Inter** for tight, architectural headlines and clean reading copy with **JetBrains Mono** for uppercase kickers, years, coordinates, and technical specs. Display headlines use negative tracking (`-0.04em` / `-2px` to `-3px`) for editorial density, while micro-labels use wide tracking (`0.16em` to `0.22em`) in uppercase.

```yaml
typography:
  display-lg:
    fontFamily: "Inter"
    fontSize: 72px
    fontWeight: 500
    lineHeight: 75px
    letterSpacing: -2.88px
  display-lg-mobile:
    fontFamily: "Inter"
    fontSize: 32px
    fontWeight: 500
    lineHeight: 36px
    letterSpacing: -1.2px
  headline-lg:
    fontFamily: "Inter"
    fontSize: 56px
    fontWeight: 600
    lineHeight: 58px
    letterSpacing: -2.24px
  headline-lg-mobile:
    fontFamily: "Inter"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 36px
    letterSpacing: -1.1px
  headline-md:
    fontFamily: "Inter"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 34px
    letterSpacing: -0.8px
  title-md:
    fontFamily: "Inter"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: -0.3px
  body-md:
    fontFamily: "Inter"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Inter"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Inter"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 1.76px
  mono-sm:
    fontFamily: "JetBrains Mono"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 14px
    letterSpacing: 1.8px
```

## Layout & Spacing

The layout uses a **Fluid-to-Max-Width Grid** capped at `1800px` with `20px` horizontal page margins on mobile and `48px` on desktop. Project archives support five structural modes—`grid3`, `grid4`, `grid8`, `bento` (supporting `1x1`, `2x1`, `1x2`, and `2x2` spans), and `list`—alongside three selectable gutter densities: `4px` (tight), `10px` (Swiss default), and `24px` (gallery).

```yaml
spacing:
  gutter-tight: 4px
  gutter-swiss: 10px
  gutter-gallery: 24px
  card-pad: 20px
  page-margin-sm: 20px
  page-margin-lg: 48px
  section: 48px
```

## Elevation & Depth

Hierarchy is conveyed through **crisp 1px hairline borders** (`outline`) and tonal surface contrast (`surface` vs. `surface-container`) rather than drop shadows. Modals and drawers use a high-opacity dark backdrop (`rgba(0,0,0,0.6)`) with subtle backdrop blur; the only shadow in the system is reserved for the floating hero call-to-action button over full-bleed photography.

## Shapes

The shape language is **strictly orthogonal (`0px`)**. Buttons, project tiles, filter pills, editorial panels, inputs, and drawers all use sharp 90-degree corners to reinforce the Swiss architectural grid. Circular rounding (`9999px`) is restricted exclusively to the `6px` live sync status dot.

```yaml
rounded:
  none: 0px
  DEFAULT: 0px
  sm: 0px
  md: 0px
  lg: 0px
  full: 9999px
```

## Motion & Micro-interaction

Motion is crisp, mechanical, and understated. Color and theme transitions resolve smoothly within `200ms`, navigation and header states settle in `300ms`, and hero imagery scales subtly (`scale(1.01)`) over `700ms` to give weight without distraction. Hovering project tiles triggers a gentle image zoom (`scale(1.03)`) with optional monochrome-to-color reveal.

```yaml
motion:
  state-change:
    duration: 200ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 300ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  hero-reveal:
    duration: 700ms
    delay: 0ms
    timingFunction: cubic-bezier(0.16, 1, 0.3, 1)
```

## Voice & Content Strategy

- **Tone of voice:** Direct, architectural, and unhurried. Copy describes materials, spatial form, and systems without marketing hype.
- **Capitalisation:** Navigation links, filter pills, kicker labels, and primary action buttons are set in **ALL CAPS** with wide letter-spacing (`VIEW PROJECTS`, `CURATED ARCHIVE`, `EDIT GRID`). Project titles and descriptions use **Title Case** and **Sentence case** respectively.
- **Terminology:** Use *Projects*, *Assets*, *Archive*, and *Studio* consistently.
- **Numbers & Dates:** Years are four-digit (`2024 / 2026`), counts appear in parentheses beside section headers (`All Projects (7)`), and grid spans use `W×H` notation (`2×2`).

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Chip** → `@components/chip.html` — `chip-action`, `chip-input`, `chip-with-icon`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`
