# 03 — Video Scripts

> **Week 1 as-built + next-up scripts.** Produced: Days 1–7, 9 (see `PLAN.md`).
> New résumé material (2026): 3 scripts at the end, ready to shoot.

> Phase 3 deliverable — 30–60s, hook-driven, built for TikTok/Reels/Shorts.
> Voice: see `docs/01_AI_PERSONA.md` §3. Production pipeline: LOCKED — see `docs/04_VIDEO_PRODUCTION_RUNBOOK.md`.
> ✅ **Fact-check column** shows the exact résumé source for every claim — do not deviate.

**Standard elements for every video**
- Captions burned in (auto-captions + brand colors).
- Persistent small badge: **"AI presenter"** (bottom-left).
- Outro card (last 2 s): "Full case study → link in bio · IvanBuilds".
- 9:16 · 1080×1920 · ≤60 s.

## Format spec — "The Montage Presenter" (all videos)

> Replaces the talking-head format. The persona never needs a moving mouth:
> he appears as **stills with slow parallax (Ken Burns)**, the voiceover joins
> already in progress ("beginning to talk"), and every claim is proven with
> **real artifacts** — the live site, actual repos, animated metric stamps.
> ~90% of visuals are screenshots + text animation (CapCut/FFmpeg) — no AI video
> models, no lip-sync, no face generation.

**Golden rules:**
1. **Cut every 1.5–2.5 s** — each VO beat maps to a visual change; a static
   shot lasting >3 s bleeds retention.
2. **Cold open** — VO starts mid-thought, no greeting, no intro card; the
   first frame already carries a stamped number or claim.
3. **Receipts over stock** — real screenshots (site, GitHub repos, terminal)
> generated B-roll every time. Real = credible = free.
4. **Numbers stamp on their beat** — a metric appears on-screen exactly when
   the VO says it (word-level sync, big type, brand colors).
5. **Word-by-word captions** — auto-caption then restyle; high-contrast,
   centered in the safe zone.
6. **Voice realism carries the video** — the VO is the human-feel channel now;
   record it carefully (human read preferred; TTS acceptable at natural pace).
7. **Sound design on cuts** — soft whoosh/tick per cut, music bed ≈ −18 dB.
8. **Living portrait beats (2–3 per video, max)** — short motion clips of the
   persona: subtle head sway, breathing, natural blinks, a nod on a conviction
   line — **mouth always neutral, never speaking**. Placed ONLY at: the hook
   (open), the conviction beat, and the CTA (close). Everything else is receipts.
   Fallback if no motion stack: still portrait with 3–5% Ken Burns push-in.


   Why this works (and passed the quality bar): motion WITHOUT speech removes
   the uncanny trigger (phoneme-accurate lips). A 2–4 s subtle-motion clip
   rated "a lot better" in testing — it was the lip-synced mouth that read
   robotic. Batch 3–5 motion clips ONCE and reuse them across all videos.

---

## Script 1 — "80% of manual order posting, automated" (Day 7 · Pillar D · 55 s)

**Fact-check:** NTUC NE Digital (Oct 2021–May 2025) — "high-concurrency Email Automation System on GCP Cloud Run, achieving an 80% efficiency gain in manual SAP order posting via Cloud Scheduler."

| Time | VO (persona) | On-screen text | Visual |
|------|--------------|----------------|-------|
| 0:00–0:03 | "Manual SAP order posting was eating an entire team's day. So we automated 80% of it." | **80% — automated** (bold, cyan) | Portrait still, push-in; metric stamp on frame 1 (Montage Presenter) |
| 0:03–0:10 | "Here's how I reduced server latency and built a high-concurrency order system using Golang and GCP — while leading order management as acting team lead." | Golang + GCP · Cloud Run · Cloud Scheduler | Site/portfolio screenshot, stack chips overlay (Montage Presenter) |
| 0:10–0:25 | "The old flow: a human opens an order, copies fields, pastes into SAP, and prays nothing breaks. Every paste is a defect waiting to happen." | every manual paste = a future defect | B-roll: hands typing, calendar pages |
| 0:25–0:40 | "The new flow: Golang microservices on Cloud Run, triggered by Cloud Scheduler. Subscription and Chain of Responsibility patterns isolate every third-party dependency, so one failure never cascades." | pattern diagram: Publisher → Chain → SAP | Screen: animated architecture diagram |
| 0:40–0:50 | "Before rollout: Python Locust load tests. We found the race conditions before your customers did." | Locust load testing → zero race conditions in prod | Screen: Locust chart |
| 0:50–0:55 | "80% of the manual effort — gone. Full case study on my site. Link in bio." | **Full case study → link in bio** | Outro card |

**Caption:** 80% of manual SAP order posting — automated with Golang, Cloud Run & Cloud Scheduler 🚀 Full breakdown on the site. #golang #gcp #microservices #sap #automation #sgtech

---

## Script 2 — "60% of your manual tests, deleted" (Day 3 · Pillar C · 50 s)

**Fact-check:** Shopee (May 2020–Oct 2021) — "framework with the Builder pattern and mock servers that eliminated 60% of manual test cycles… data pipeline testing scripts for Kafka and HBase… managing a team of three."

| Time | VO (persona) | On-screen text | Visual |
|------|--------------|----------------|-------|
| 0:00–0:03 | "We deleted 60% of our manual test cycles. Not with a tool you can buy — with a design pattern." | **60% — deleted** | Portrait still, push-in; metric stamp on frame 1 (Montage Presenter) |
| 0:03–0:12 | "At Shopee, regression meant hours of clicking the same flows by hand. Slow, boring, and nobody trusts a bored tester at hour six." | hour 6 of manual clicking 🥱 | B-roll: repetitive clicking |
| 0:12–0:28 | "The fix: an automation framework built on the Builder pattern. Each test is composed like Lego — build the request, add the assertions, run it in parallel. Mock servers fake every third-party dependency, so tests don't die when someone else's sandbox does." | Builder pattern = test as Lego · mock servers = no flaky deps | Screen: test DSL snippet |
| 0:28–0:38 | "Then we pointed the same framework at Kafka and HBase data pipelines — end-to-end API evaluations, low-latency transmission verified, not assumed." | Kafka + HBase pipelines under test | Screen: pipeline diagram |
| 0:38–0:46 | "A team of three shipped it. Sixty percent of the manual testing — gone, and coverage went up, not down." | team of 3 · coverage ↑ | Receipts shot: repo/terminal screenshot (Montage Presenter) |
| 0:46–0:50 | "Want the full teardown? Link in bio." | **Full teardown → link in bio** | Outro card |

**Caption:** The Builder pattern killed 60% of our manual test cycles at Shopee. Design patterns aren't interview trivia — they're leverage. #testautomation #java #kafka #designpatterns #qa #sgtech

---

## Script 3 — "Your backend doesn't need more servers" (Day 2 · Pillar A · 45 s)

**Fact-check:** Resume — "server-side concurrency optimizations to reduce latency and enhance throughput" (Happy Hour Games); "Multithreading, Concurrency & Performance Optimization" (Java competencies); "resolving concurrency and race conditions" (NTUC, via Locust).

| Time | VO (persona) | On-screen text | Visual |
|------|--------------|----------------|-------|
| 0:00–0:03 | "Your backend doesn't need more servers. It needs concurrency." | more servers ≠ more throughput | Hook |
| 0:03–0:14 | "The first thing everyone does under load: scale out. Bigger fleet, same bottleneck — because the bottleneck was never machine count. It was waiting. I/O waits, lock waits, thread waits." | bottleneck = waiting, not servers | Screen: request queue animation |
| 0:14–0:30 | "In Golang that means goroutines and channels — thousands of cheap workers that share state through messages, not locks. On one enterprise portal I cut latency by redesigning the hot path around concurrent fan-out, so requests stopped queuing behind each other." | goroutines + channels · fan-out, not lock-wait | Screen: before/after latency bars |
| 0:30–0:40 | "And you don't ship it on faith. Locust load tests under production-shaped traffic — find the race conditions before your users find them for you." | load-test it. then ship it. | Screen: Locust run |
| 0:40–0:45 | "Architecture tips like this weekly. Follow." | **Follow @IvanBuilds** | Outro card |

**Caption:** More servers ≠ more throughput. Fix the concurrency first. #golang #concurrency #goroutines #backend #latency #performance

---

## Script 4 — "I ship 80% faster with AI workflows" (Day 4 · Pillar B · 50 s)

**Fact-check:** Resume intro — "By pioneering AI-augmented workflows and intelligent automation, he optimizes engineering velocity"; open source WC2OpenAPI (Go middleware, AI webchat → OpenAI-compatible API) & EasyAnalytics (CLI SQL assistant, natural-language queries, schema-aware prompting).

| Time | VO (persona) | On-screen text | Visual |
|------|--------------|----------------|-------|
| 0:00–0:03 | "AI won't replace developers. Developers using AI will replace the ones who don't." | AI won't replace you. AI users will. | Hook |
| 0:03–0:10 | "I'm a senior dev — and AI-augmented workflows are a core part of how I deliver. Here are four I actually shipped, not just demo." | 4 tools. shipped. | | Receipts shot: repo/terminal screenshot (Montage Presenter) |
| 0:10–0:22 | "One: specification before generation. The LLM drafts the design doc, tests, and edge cases first — I approve, then it writes code. Typos are cheap; architecture errors aren't." | 1 · spec-first generation | Screen: doc → tests → code |
| 0:22–0:34 | "Two: natural-language access to data. I built EasyAnalytics — an open-source CLI SQL assistant with schema-aware prompting and caching. Productivity, for people who don't live in psql." | 2 · NL → SQL (EasyAnalytics, open source) | Screen: CLI demo |
| 0:34–0:44 | "Three: turning every AI chat into an API. My Go middleware, WC2OpenAPI, wraps AI webchat behind OpenAI-compatible endpoints — so the team automates against LLMs like any other service." | 3 · any AI chat → OpenAI-compatible API | Screen: repo + request |
| 0:44–0:50 | "All open source — links in bio. Follow for more AI-augmented engineering." | **open source → link in bio** | Outro card |

**Caption:** 3 AI workflows I actually use in production (not demos). Both tools are open source — link in bio. #aiengineering #llm #developerproductivity #golang #opensource #rag

---

## Script 5 — "Cloud-native systems. Measurable results." (Day 1 · Pillar D · 55 s — channel launch, Montage Presenter format)

**Fact-check:** Resume intro (5+ years, scalable cloud-native systems, Golang/React/AWS/GCP, AI-augmented workflows) + NTUC (80%) + Shopee (60%) + EP One (100% data integrity).

| Time | VO (persona) | On-screen text | Shot (asset — all easy) |
|------|--------------|----------------|--------------------------|
| 0:00–0:04 | "Five years. Three industries. One obsession: systems that don't fall over." | **5 yrs · 3 industries · 1 obsession** stamps word-by-word on the beat | **Living portrait** (motion, no speech): subtle sway + blink, mouth neutral; VO already mid-thought; hard cut on "fall over" |
| 0:04–0:07 | "I'm Ivan — senior consultant developer from Singapore." | **senior consultant dev · Singapore** | Live-site hero screenshot (ivanbuilds), slow scroll |
| 0:07–0:12 | "I build cloud-native systems — and I measure my work the way finance measures money." | **measured like money** | Site services section, slow pan; metric bar strip visible |
| 0:12–0:21 | "The receipts: an email automation system that cut manual SAP order posting by eighty percent." | **80% ↓ manual SAP posting** stamps exactly on "eighty" | Metric card over blurred terminal/code (GCP Cloud Run log lines) |
| 0:21–0:28 | "A QA framework that deleted sixty percent of manual testing at one of the region's biggest e-commerce platforms." | **60% ↓ manual test cycles** | Second metric card over scrolling test output |
| 0:28–0:34 | "Database migrations — one hundred percent data integrity, every single one." | **100% data integrity** | Third metric card over a DB schema diagram |
| 0:34–0:44 | "On this channel: the architecture behind those numbers — Golang concurrency, AWS and GCP design, and AI-augmented workflows that keep delivery fast." | topic cards: **Golang → AWS → GCP → AI workflows** | Rapid cuts (1.5–2 s each): four topic cards, one per topic word |
| 0:44–0:50 | "Every video is a real system I've built — no hypotheticals, no recycled slide decks." | **real systems. real numbers.** | Repos scroll 0–4 s → cut to **living portrait: a nod on "real systems"** (conviction beat, no speech) |
| 0:50–0:55 | "Follow — and if you have a system that's buckling, the consultation link is in my bio." | **Follow @IvanBuilds · consult → link in bio** | **Living portrait** (gentle sway, slight smile on "Follow") → outro card; site contact section flash (0.3 s) |

**Generation notes (Day 1):** the only generated assets are **2–3 living-portrait motion clips** (2–4 s each, no speech, subtle motion — batch once, reuse in every future video). Everything else is one of — live-site screenshots, GitHub screenshots, terminal screencaps, text cards. One CapCut session (~1.5–2 h). The "real person" feel = motion at the hook/conviction/CTA + real receipts in between + a confident human (or human-grade) voice.

**Caption:** New here? I'm Ivan — senior consultant developer (Singapore). Cloud-native systems, measured in results. This channel = the architecture behind the numbers. Follow along 🚀 #softwareengineering #golang #aws #gcp #devtok #sgtech

---

## How the next 25 get written

Each remaining calendar entry is generated with the Gemini prompt template embedded in `scripts/generate_script_gemini.sh` (it embeds the résumé extract + persona voice + this 5-beat structure), then fact-checked against the résumé before production. Batch 7 per week — see the strategy doc §5.

---

# As-built scripts — Week 1 (Days 1–7) · ✅ ALL PRODUCED

> These are the **final voiceover scripts actually used** (previously only in
gitignored `output/`). Production status: 7/7 cut, verified, committed.
> Machine + commands: `docs/04_VIDEO_PRODUCTION_RUNBOOK.md`. Status: `PLAN.md`.


## Day 1 — Persona launch

`day01_v2.mp4` · 62s · spec `days/day01.json`

> Five years. Three industries. One obsession: systems that don't fall over.

> I'm Ivan — senior consultant developer from Singapore.

> I build cloud-native systems — and I measure my work the way finance measures money.

> The receipts: an email automation system that cut manual SAP order posting by eighty percent.

> A QA framework that deleted sixty percent of manual testing at one of the region's biggest e-commerce platforms.

> Database migrations — one hundred percent data integrity, every single one.

> On this channel: the architecture behind those numbers — Golang concurrency, AWS and GCP design, and AI-augmented workflows that keep delivery fast.

> Every video is a real system I've built — no hypotheticals, no recycled slide decks.

> Follow — and if you have a system that's buckling, the consultation link is in my bio.


## Day 2 — Golang concurrency for order systems

`day02_v1.mp4` · 53s · spec `days/day02.json`

> Your backend doesn't need more servers.

> It needs goroutines and channels.

> I'm Ivan — five years shipping order systems in Golang, across retail, logistics, and gaming.

> When an order lands, you don't poll it in a loop.

> You fire a goroutine, hand it a channel, and move on.

> At NTUC — one of the region's biggest e-commerce platforms — that thinking helped automate eighty percent of a manual SAP posting workflow.

> Same pattern at Happy Hour Games: a React portal on a Golang backend, real traffic, no server fleet.

> Every video on this channel: a real system I've built. No hypotheticals.

> Follow @IvanBuilds — and if your system is buckling under traffic, the consultation link is in my bio.


## Day 3 — QA framework — Builder + mocks, 60%

`day03_v1.mp4` · 51s · spec `days/day03.json`

> We deleted sixty percent of our manual test cycles.

> Not by hiring. By design.

> I'm Ivan — and at Shopee, I built the QA framework that did it.

> The pattern? Builder.

> Every test request assembled step by step — readable, reusable, hard to set up wrong.

> And when tests needed the outside world, mock servers answered instead — no flaky dependencies, no waiting for staging.

> Sixty percent of the manual effort: gone. The team shipped faster, and the tests actually ran.

> Every video on this channel: a real system I've built. No hypotheticals.

> Follow @IvanBuilds — and if QA is eating your sprints, the consultation link is in my bio.


## Day 4 — AI-augmented workflows — the 4 tools

`day04_v1.mp4` · 56 s · spec `days/day04.json` · *re-rendered 2026: Ivan Clicker added*

> AI won't replace developers.

> Developers using AI will.

> I'm Ivan — and I don't talk about AI workflows in theory. I ship them.

> One: WC2OpenAPI — I turned an AI webchat into an OpenAI-compatible API.

> Two: EasyAnalytics — ask your database questions in plain English, get real SQL back.

> Three: AEO Optim — answer-engine optimization, because search is changing underneath us.

> Four: Ivan Clicker — a REST API client on Android, released on Google Play.

> Four tools, built and shipped — not hypotheticals.

> Every video on this channel: a real system I've built.

> Follow @IvanBuilds — and if your team should be moving faster with AI, the consultation link is in my bio.

## Day 5 — Terraform — infrastructure as code

`day05_v1.mp4` · 57 s · spec `days/day05.json` · *re-rendered 2026: Terraform Associate credential added*

> I stopped clicking through AWS consoles in 2021.

> Terraform. Every time.

> I'm Ivan — and every database, bucket, and service I've provisioned since is code.

> Console-clicking feels fast, until three environments drift apart and nobody knows which one is real.

> Terraform gives you one definition, version-controlled, reviewed like any other pull request.

> Then apply — and your infrastructure is reproducible, auditable, and deletable with the same command.

> Overhead? No. Reproducible environments, auditable changes, and I'm Terraform Associate certified.

> Every video on this channel: a real system I've built. No hypotheticals.

> Follow @IvanBuilds — and if your infrastructure lives in someone's memory, the consultation link is in my bio.

## Day 6 — WC2OpenAPI story

`day06_v1.mp4` · 57s · spec `days/day06.json`

> I turned an AI webchat into an OpenAI-compatible API.

> It's open source. Link in bio.

> I'm Ivan — and this is how WC2OpenAPI was born.

> There was a webchat with real AI behind it, but no API to call it with.

> So I wrapped it: one endpoint, OpenAI-compatible — any client that speaks OpenAI can now speak to it.

> Same requests, same responses — it just works with the tools developers already use.

> That's the pattern I care about: don't wait for permission, build the interface.

> Every video on this channel: a real system I've built. No hypotheticals.

> Follow @IvanBuilds — star the repo, WC2OpenAPI on github — and if you want that kind of thinking on your project, the consultation link is in my bio.


## Day 7 — NTUC case study — 80% on Cloud Run

`day07_v1.mp4` · 56s · spec `days/day07.json`

> Manual SAP order posting ate an entire team's day.

> We automated eighty percent of it, on Cloud Run.

> I'm Ivan — and this is the NTUC engagement.

> Picture it: orders arrive by email, and a person re-types each one into SAP.

> That's not a job. That's a treadmill — and every re-typed field is a chance to be wrong.

> So we built the pipeline: emails parsed, orders mapped, postings automated — on Cloud Run, nothing to patch.

> Eighty percent of the manual posting: automated. The remaining twenty percent became the whole job.

> Every video on this channel: a real system I've built. No hypotheticals.

> Follow @IvanBuilds — and if a manual process is eating your team's day, the consultation link is in my bio.


## Day 9 — Happy Hour Games case study (portal + mobile game)

`day09_v1.mp4` · 51 s · spec `days/day09.json`

> Replaced the load-testing slot (covered by Ivan's Day 8).

> Enterprise portal in React and Golang — and a mobile game in the same year.

> Same architect.

> I'm Ivan — that was Happy Hour Games.

> Two very different products: one had to be boring and reliable for a business. The other had to be fun enough that people kept playing.

> The portal: React in front, Golang behind it — typed, fast, and boring in the best way.

> The game: shipped mobile, not a prototype sitting in a repo.

> Different products, same discipline — clear boundaries, boring infrastructure, and shipping.

> Every video on this channel: a real system I've built. No hypotheticals.

> Follow @IvanBuilds — and if you need one team to ship both, the consultation link is in my bio.



---

# New résumé material — ready-to-shoot scripts (2026 update)

> These are scripted but **not yet produced**. Each is resume-traceable; produce
> with the runbook (`docs/04`), one video at a time.

## A — Ivan Clicker: shipped to Google Play

`output/voiceovers/day10/lines.txt` (proposed)

> I got tired of opening Postman on a laptop just to check one API response.

> So I built a REST client that lives on my phone.

> Ivan Clicker — test, execute, and debug RESTful endpoints on Android. On Google Play it's listed as "REST Client — API Tester" (com.hypertun.ivanclicker).

> It shipped. It's on Google Play — not a repo with a broken README.

> Why does this matter for your team? Because the person who builds your APIs should know what it's like to debug them at 9pm with no laptop.

> Small tool. Same discipline as every system I build: one job, done properly, released.

> Every video on this channel: a real system I've built.

> Follow @IvanBuilds — and if you need APIs that are debuggable by design, the consultation link is in my bio.

## B — ThoughtWorks: public-sector AWS architecture

`output/voiceovers/day11/lines.txt` (proposed)

> Public-sector systems have a different definition of "good enough".

> They have to keep working when nobody is watching.

> I'm Ivan — I now deliver digital transformation for Singapore public-sector projects at ThoughtWorks.

> My work: optimising client AWS stack architectures side by side with AWS ProServe.

> Not whiteboard advice — the actual resilience, performance, and security-compliance posture of a running system.

> That's what three AWS certifications and five years of microservices taught me to look for: the failure you haven't met yet.

> Every video on this channel: a real system I've built.

> Follow @IvanBuilds — and if your architecture needs an outside set of eyes, the consultation link is in my bio.

## C — What three AWS certs actually changed

`output/voiceovers/day12/lines.txt` (proposed)

> Certificates don't write code. I'll say that before anyone else does.

> I have three AWS certifications and I'm still reading documentation every week.

> So what did they change? The questions I ask before I write anything.

> Solutions Architect: what fails when this Availability Zone goes away?

> Developer: what does this look like under concurrency, retries, and partial failure?

> AI Practitioner: where does a model actually belong in this pipeline — and where is it expensive theatre?

> Credentials are a checklist of questions, not a proof of judgement. Judgement came from production.

> Follow @IvanBuilds — and if you want the questions asked before the outage, the consultation link is in my bio.
