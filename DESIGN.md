# DESIGN.md — eda-reg.ru Layout, Spacing & Design Token Contract

Canonical UI/UX layout and visual contract for `eda-reg.ru`. All future layout, spacing, typography, and responsive edits MUST align with this contract and use tokens from `assets/tokens.css`.

## 1. Selected Foundation
- **Primary structural system:** **Apple Human Interface Guidelines (Layout)** — clear visual hierarchy, generous whitespace, safe-area padding, comfortable touch targets, and distraction-free conversion focus.
- **Specialist responsive reference:** **Material Design 3 (Canonical Window Size Classes)** — deterministic layout transitions across phone, tablet/mid-width, and desktop without awkward intermediate states or text orphans.
- **Why this fits:** `eda-reg.ru` is a mobile-first consumer onboarding funnel (75%+ mobile traffic from Direct/VK/Telegram + desktop comparison traffic).

## 2. Grid & Containers
- **Landing & Hub pages** (`index.html`, `/ky/`, `/uz/`, `/tg/`, `/city/`, `/city/<slug>/`): max container width `--container-main` (`1160px`), centered, horizontal padding `--gutter-desktop` (`20px`) on tablet/desktop and `--gutter-mobile` (`16px`) on mobile.
- **Reading / Legal pages** (`/guide/*`, `/privacy/`): max container width `--container-reading` (`840px`), centered.
- **Section alternation:** Adjacent sections alternate `--color-bg` (`#FFFFFF`) and `--color-bg-alt` (`#F4F8FB`) so visual boundaries are clear without heavy borders.
- **Alignment rules:**
  - Never restrict subtitles or helper text with an arbitrary narrow `max-width` (e.g., `540px`) inside a full-width single-column block — allow `max-width: 100%` so text flows naturally to the container width.
  - Callout bars: `.cp-final-cta` centers both heading/copy (`text-wrap: balance`) and CTA; `.cp-memo-bar` left-aligns helper text with a full-width centered primary CTA underneath.
  - KPI pills (`.cp-kpi-pill`) center content vertically and horizontally; when container width permits (`@container (min-width: 720px)` on `.cp-hero-kpis`), render in a single crisp horizontal line; otherwise stack cleanly in 2 centered lines.

## 3. Spacing & Density Scale (4px / 8px Ramp)
Use discrete token steps from `assets/tokens.css`:
- Micro-gaps (icon-to-text, chip grids): `--space-1` (`4px`), `--space-2` (`8px`), `--space-3` (`12px`).
- Card inner padding & element rhythm: `--space-4` (`16px`), `--space-5` (`20px`), `--space-6` (`24px`).
- Section vertical padding: `--space-10` (`40px`) mobile, `--space-12`–`--space-16` (`48px`–`64px`) desktop.
- Modal / Bottom-sheet rhythm: `14px` after heading, `20–22px` after body text, `16–20px` before CTA buttons (scaled down proportionally on mobile).

## 4. Typography, Radii & Surface Hierarchy
- **Font family:** `--font-sans` (self-hosted `Manrope`, zero external Google Fonts).
- **Visual CTA hierarchy:**
  - Primary registration CTA (`.cp-btn-primary`): `--color-accent` (`#00A8E8`) with `#FFFFFF` text (accepted brand decision — do not darken to `#0077B6` or switch to dark text for WCAG AA), `62–64px` height on desktop (`58px` mobile), full column width in Hero and heading-matched (`560px`) in Final CTA, strong elevation `--shadow-cta`.
  - Secondary Telegram support CTA (`.cp-btn-tg` / `.cp-btn-tg-dark`): visually subordinate (`38–42px` height, `13.5px` font, neutral surface) so registration remains the unmistakable primary action.
- **Radii language:** `--radius-sm` (`12px`) for inputs/compact buttons, `--radius-md` (`16px`) for cards/pills, `--radius-lg` (`22px`) for hero media/modals, `--radius-pill` (`999px`) for badges/chips.
- **Semantic surfaces:** Benefit/confirmation chips inside Exit-Intent use soft green (`--color-success-bg` / `--color-success-border` / `--color-success-text`).

## 5. Responsive Breakpoints (M3 Window Size Classes)
- **Compact (Mobile):** `<= 640px` — single-column stack, full-width primary CTAs, Bottom Sheet for Exit-Intent, safe-area bottom inset, minimum touch target `36px` (compact header controls) / `44px+` (all primary interactive controls).
- **Medium (Tablet / Narrow Desktop):** `641px – 1024px` — single-column Hero with full-width horizontal 3-pill KPI row (single-line centered via container query), 2-column grids where appropriate.
- **Expanded (Desktop):** `> 1024px` — 2-column Hero (copy left, courier visual right), 3-column grids for benefits, stages, and transport format cards.
- **Overflow invariant:** Zero horizontal scroll (`scrollWidth <= innerWidth`) across all 37 pages at `390px`, `768px`, `980px`, and `1440px`.

## 6. Token Discipline (No Arbitrary / Magic Values)
- `assets/tokens.css` is the single source of truth for colors, spacing, radii, typography, and shadows across all 37 pages (main, localized, city hub, city pages, guides, privacy).
- Do not introduce one-off hex colors (e.g., `#F5F7FA`, `#1A1A1A`, `#E5E7EB`) or arbitrary pixel overrides when a token exists in `assets/tokens.css`.
- Every UI change must be verified visually/structurally across mobile (`390px`), medium (`980px`), and desktop (`1440px`), followed by `python3 scripts/verify.py`.
