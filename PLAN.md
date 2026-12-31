# IvanBuilds — Project Plan & Status Tracker

> Status legend: ✅ done by the build agent · ⬜ **your** next actions
> Last updated: 2026-12-04 · **Résumé v2 ingested** (ThoughtWorks, 4th AWS/Terraform certs, Ivan Clicker on Google Play)

---

## Phase 1 — Data Extraction & Persona Development · ✅ COMPLETE

- [x] Extract all technical expertise, projects, and metrics from **"48451 – Senior Consultant Developer – Ivan Yeo.docx.pdf"** (3 pages, 5 roles, 3 open-source projects, 8 skill groups, 5+ certs)
- [x] Extract key consulting selling points — cloud architecture (AWS/GCP), high-performance Golang backends, React/TypeScript frontends, leadership & optimization metrics (80% efficiency gain, 60% test-cycle reduction, 100% data integrity)
- [x] Define AI persona — name/handle options generated with recommendation: **"Ivan" digital twin, `@IvanBuilds`** (alternatives: `@neo.builds`, `@atlas.codes`) → `docs/01_AI_PERSONA.md`
- [x] Visual prompt blueprint for Google Imagen 3 — master identity prompt, negative prompt, consistency protocol (fixed seed + reference-image editing), output matrix per platform → `docs/01_AI_PERSONA.md` §2
- [x] Voice/tone definition — authoritative, highly technical yet accessible, results-oriented; 5 voice rules + sample lines + brand kit → `docs/01_AI_PERSONA.md` §3
- [x] AI-presenter disclosure policy (site badge + platform labels + video watermark)

## Phase 2 — Web Development (Vue.js) · ✅ COMPLETE

- [x] Scaffold Vue 3 project with Vite (`package.json`, `vite.config.js`, Tailwind CSS 4 via `@tailwindcss/vite`)
- [x] `HeroSection.vue` — AI-influencer portrait slot (Imagen 3 render + SVG placeholder fallback), value proposition from the résumé, CTAs
- [x] `Portfolio.vue` — all 5 résumé projects mapped with roles, periods, highlights, tech stacks, and result badges (Happy Hour Games, NTUC NE Digital, Shopee, EP One, Infineon)
- [x] `ContactForm.vue` — Name / Email / Inquiry type / Message with full client-side validation
- [x] Inquiry delivery — Cloudflare Worker (`src/worker.js` + `src/contact.js`): form → `/api/contact` → **Telegram message to your phone** (the only delivery path, no email fallback — if delivery is impossible the form shows an honest error banner); bot token + chat id stay server-side, honeypot + validation + HTML-escaping server-side
- [x] Extra sections for lead-gen: sticky nav, metrics bar, services, open source, skills/certs, footer
- [x] `deploy.yml` GitHub Action — `npm ci` → build with `BASE_PATH=/<repo>/` → publish `dist/` to the **`gh-pages`** branch
- [x] Client env wiring in CI workflow (optional secret overrides; defaults baked into `src/data/site.js`)
- [x] Production build verified (107 KB JS / 40 KB gzip) + SSR render smoke test + `BASE_PATH` build test

## Phase 3 — Content Generation Pipeline · ✅ DOCS & TOOLS COMPLETE · ⬜ MEDIA ASSETS PENDING

- [x] 30-day content calendar for TikTok / Reels / Shorts — 4 pillars (Architecture Tips, AI-Augmented Workflows, Engineering Velocity, Case Studies), day-by-day hooks, hashtag pools, batch plan, KPIs → `docs/02_CONTENT_STRATEGY.md`
- [x] First 5 fully-produced scripts (30–60 s, hook-driven, résumé-verified, with VO/onscreen/visual beats + fact-check columns) → `docs/03_VIDEO_SCRIPTS.md`
- [x] Gemini script-generation prompt (persona voice + résumé fact base + 5-beat structure) → embedded in `scripts/generate_script_gemini.sh`
- [x] Runnable scripts kept: `generate_script_gemini.sh` (scriptwriting), `generate_avatar_imagen3.sh` (portrait/scene edits) — voiceover + video scripts removed in the stack reset
- [x] **Generate the actual media** — master portrait, living-portrait set, brand voice, and **launch-week videos 1–7** all produced. Runbook: `docs/04_VIDEO_PRODUCTION_RUNBOOK.md`; as-built scripts: `docs/03` (Week 1 section)

## Phase 4 — Review & Handoff · ✅ COMPLETE

- [x] Verify all claims strictly match the résumé — **automated audit: 30/30 claims traced to the PDF** (metrics, roles, projects, stacks, certifications)
- [x] Test inquiry delivery — functional tests passing (mode detection, validation blocking, correct JSON payload POST, Telegram payload + chunking + escaping, success/error/reset states; error paths handled gracefully)
- [x] Finalized codebase, deployment instructions (`README.md`), and first 5 social scripts committed
- [x] Contact mode fallback set with real address baked in (`src/data/site.js`)

---

## ⬜ NEXT ACTIONS — for Ivan (in order)

### A. Launch the website (≈15 min — hosting choice)

**Recommended: Cloudflare Workers** — Workers with static assets is Cloudflare's current platform (Pages is in maintenance mode): free serverless function (`src/worker.js` → `src/contact.js`, built ✅) that delivers every contact-form submission to your phone as a **Telegram message** — the only delivery path. Two server-side secrets, nothing else; replies to leads are composed from Gmail via the tappable mailto link. Also: root-domain serving (no base-path config), preview URLs per branch, edge CDN with a Singapore PoP.

- [x] **1. Cloudflare deploy** — ✅ done: live at https://ivanbuilds.ivangemini930.workers.dev (Workers + static assets; build `npm run build`, deploy `npx wrangler deploy`)
- [x] **2. Funnel verified live** — ✅ production POST → `200 {"ok":true}` → Telegram ping delivered; still worth one manual browser-form pass (visitor UX: green banner → phone ping → tap "Reply to…")
- [ ] **3. (Alternative: GitHub Pages)** — works from the same repo via `deploy.yml` → `git push origin main` → repo **Settings → Pages → Source: `gh-pages` branch** → live at `https://hypertun.github.io/Persona1/` — but the form there falls back to the mailto draft (no serverless function available on GH Pages)
- [ ] **4. (Optional custom domain)** — add `ivanbuilds.dev` (or similar) in Cloudflare → Custom domains

### B. Set up the AI generation pipeline (≈30 min, one-time)

- [x] **4. Media pipeline — LOCKED** — free-cloud generation + local assembly: living portraits via HF Space (Wan 2.2 I2V ZeroGPU, `gen_portrait_space.py`, ~30 s/clip, identity 0.997), voice via Higgs Audio v3 clone (`voice_reference.wav` pins the brand voice, Metal backend, seconds per line), typographics via PIL (`gen_cards.py`, fit-checked), assembly via ffmpeg (`assemble_video.py`). Day-1 video complete: `output/final/day01_v2.mp4` (62 s, 1080x1920). Face never speaks; voice never over a face; end-on-face smile + CTA overlay.
- [x] **5. Master persona portrait** — ✅ done: Gemini web app master (§2.1 prompt) → raw kept at output/imagen/master-raw.jpg (gitignored) → served as public/images/avatar.jpg (1600px, 265 KB) — hero + OG live on the deployed site
- [x] **6. Living-portrait set — ✅ 3 clips** (hook sway, conviction nod, CTA smile) via Space API, identity 0.997, batch-once, reused across the 30-day calendar. Spares (breathing, head-turn) deferred — ZeroGPU daily quota; regenerate any time via `gen_portrait_space.py`.

### C. Week 1 video production · ✅ 7/7 COMPLETE (2026-12-04)

| Day | Topic | File | Length |
|---|---|---|---|
| 1 | Persona launch | `output/final/day01_v2.mp4` | 62 s |
| 2 | Golang concurrency | `output/final/day02_v1.mp4` | 53 s |
| 3 | QA framework / 60% | `output/final/day03_v1.mp4` | 51 s |
| 4 | AI workflows / 3 repos | `output/final/day04_v1.mp4` | 52 s |
| 5 | Terraform / IaC | `output/final/day05_v1.mp4` | 58 s |
| 6 | WC2OpenAPI story | `output/final/day06_v1.mp4` | 57 s |
| 7 | NTUC case study (week closer) | `output/final/day07_v1.mp4` | 56 s |

One voice across all seven (96–118 Hz Higgs clone, `voice_reference.wav` + seed 11); one face (appears only at the close); machine: Space portraits → Higgs VO on Metal → PIL cards (fit-checked) → spec-driven ffmpeg assembler (`days/dayNN.json`). Four consecutive one-shot builds. Full runbook: `docs/04_VIDEO_PRODUCTION_RUNBOOK.md`.

### ⬜ D. NEXT — publish + Week 2 (for Ivan, in order)

### E. Résumé v2 (2026) — applied site-wide · ✅ DONE

Source of truth switched to `~/Downloads/YeoChongHan.pdf`. New material:

| New fact | Where it landed |
|---|---|
| **ThoughtWorks** — Senior Consultant / Software Engineer (May 2026 – present), public-sector digital transformation, AWS ProServe collaboration | `site.js` projects[0] (new), `profile.role`, hero + footer, `docs/01`, `docs/02` addendum |
| **3 AWS certs + HashiCorp Terraform Associate** (SAA Sep 2026, Developer Oct 2026, AI Practitioner Nov 2026, Terraform Dec 2026) | `profile.certifications` (dated), credentials grid, SEO description, Day 5 re-render |
| **Ivan Clicker** — Android REST-endpoint debugger, released on Google Play | `openSource` (4th card), "Open source & apps" section, `repos.png`, **Day 4 re-render** |
| HHG: period May 2025 – May 2026, role Full Stack Software Engineer, game = Hexaplus/TravelSort (TypeScript · Cocos Creator) | `site.js`, `docs/02` |
| Courses split from certifications (11 completed courses) | `profile.courses` + SkillsSection 3-column credentials |

**Re-rendered videos:** `day04_v1.mp4` (56 s, 4 tools incl. Play Store release) · `day05_v1.mp4` (57 s, Terraform Associate claim). All gates re-passed.
**Latent bug fixed:** anchor matcher is case-insensitive, so Day 4's `"Developers"` anchor had snapped to line 1's *"developers."* — now `"using"`.
**Play Store link wired:** `https://play.google.com/store/apps/details?id=com.hypertun.ivanclicker` (verified 200). Listing title on Play is "REST Client — API Tester"; the site card keeps the résumé name "Ivan Clicker" and links out.

- [ ] **1. Post Day 1 tonight** (7:30–9:00pm SGT): AI-content label ON, bio link → `https://ivanbuilds.ivangemini930.workers.dev`, caption + hashtags from `docs/02`/`docs/03`; then one video/day (6+ days of buffer exist).
- [ ] **2. Rotate the Telegram bot token** (it was pasted in chat during setup — @BotFather → Revoke), update the Cloudflare secret + local `.dev.vars`, then re-run the funnel test (site form → phone buzz).
- [x] **Day 8 — load testing/Locust** — produced by Ivan (own cut); the traffic-spike/Locust topic is therefore burned.
- [x] **Day 9 — Happy Hour Games case study** — `output/final/day09_v1.mp4` (51 s); built from the calendar's Day-10 topic since Day 8 covered the load-testing slot. Note: video numbering is 1 day ahead of `docs/02` from here on.
- [ ] **3. Week 2 queue (backend depth, `docs/02` §3):** Day 8 race conditions/Locust · Day 9 load-test before launch · Day 10 HHG case study · Day 11 Chain of Responsibility · Day 12 EasyAnalytics · Day 13 CI/CD as design · Day 14 Cloud Run vs EC2.
- [ ] **4. Optional parked items:** Pixabay CC0 music bed (−18 dB, one ffmpeg mix); LatentSync lip-sync via Space if a speaking face is ever wanted; spares (breathing/head-turn portraits) when ZeroGPU quota refreshes.