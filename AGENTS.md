# AGENTS.md — eda-reg.ru (courier-partner)

## 1. Repository Purpose
Public static GitHub Pages site (`https://eda-reg.ru/`, repo `RomanShe19/courier-partner`) for onboarding delivery courier-partners across Russia in 4 languages (`RU`, `KY`, `UZ`, `TJ`).

## 2. Canonical Source Map
- `index.html` — Primary Russian landing page (source template for localized/city variants, includes interactive 179-city checker and 50/50 Exit-Intent A/B test).
- `ky/index.html`, `uz/index.html`, `tg/index.html` — Static localized landing pages (`hreflang` cluster with `/`).
- `city/index.html` + `city/<slug>/index.html` — Hub + 25 priority city landing pages (each passes `utm_content=city_<slug>_<mode>` when no external ad `utm_content` is present).
- `guide/samozanyatost/`, `guide/formats/`, `guide/sng/` (+ `ky/`, `uz/`, `tg/`) — SEO guide pages with `Article` + `BreadcrumbList` JSON-LD.
- `privacy/index.html` — 152-FZ privacy policy page.
- `assets/webp/*.webp`, `assets/fonts/manrope.css` (+ `.woff2`), `assets/tokens.css`, `assets/icon.svg` — Self-hosted media, local fonts, and canonical Design Tokens (no external Google Fonts).
- `DESIGN.md` — Canonical layout, spacing, responsive breakpoint, and Design Token contract (read before any UI/CSS/layout change).
- `sitemap.xml`, `robots.txt`, `CNAME` — Search engine & custom domain configuration.
- `scripts/verify.py` — Deterministic repository & compliance gate (also enforced in `.github/workflows/verify.yml`).

## 3. Task Routing
- **Copy / UI / CTA / Exit-Intent changes:** Update `index.html`, then mirror to `ky/`, `uz/`, `tg/` and `city/*/` if the component is shared.
- **Rate / Partner URL / Analytics ID changes:** Update `CP_CONFIG` across all landing pages and CTA links in `guide/*` and `city/index.html`.
- **New city or guide pages:** Add page, update internal footer/hub links, add URL to `sitemap.xml`, and run verification.

## 4. Non-Negotiable Invariants
1. **Zero partner stop-words** in all visible HTML, `<title>`, `<meta>`, JSON-LD, and JS copy dictionaries across all 4 languages:
   - Forbidden: `работа`, `зарплата`, `оплата труда`, `ставка`, `трудоустройство`, `по ТК`, `трудовые отношения`, `смены`, `рабочие дни`, `гибкий график`, `свободный график`, `наши курьеры`, `сервис доставки еды`, monthly income figures.
   - Allowed: `курьер-партнёр`, `партнёр сервисов заказа еды`, `свободное расписание`, `слоты`, `доход до 3 400 ₽ в день`, `еженедельные / ежедневные выплаты`, `самозанятость или партнёрский парк`.
2. **Public repo boundary:** Never commit internal working files, ad strategies, payout tables, ZIP archives, or secrets. Keep them in `.gitignore`.
3. **Self-hosted performance:** Do not reintroduce `fonts.googleapis.com` or unoptimized raw images.
4. **Analytics & Attribution:** Preserve Yandex.Metrika counter (`115109185`), goals (`partner_redirect`, `qualified_redirect`, `click_tg_support`, `calc_interact`), and non-destructive UTM forwarding (`utm_content` overrides only `blank`).

## 5. Verification & Definition of Done
Run before every commit/push:
```bash
python3 scripts/verify.py
```
A change is done only when `scripts/verify.py` exits `0` (all HTML pages pass stop-word check, JS syntax check via `node --check`, JSON-LD validation, local link resolution, canonical check, and `sitemap.xml` parity) and `git status` contains no ignored/internal files.
