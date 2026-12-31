# 04 — Video Production Runbook (the locked machine)

> Status: **LOCKED & OPERATIONAL** — 7/7 launch-week videos produced one-shot with this runbook.
> Replaces the deleted `04_GENERATION_PIPELINE.md` (ComfyUI/Wan-local/edge-tts stacks — all removed).
> Principle: **generate the ~3% that needs AI elsewhere (free cloud), do the 97% with pixels + ffmpeg here.**

## 1. Architecture (why this design won)

| Layer | Tool | Cost | Time/video |
|---|---|---|---|
| Living portraits (3 clips, batch-once) | HF Space `Saravutw/WAN2.2_I2V_LIGHTNING_4-8step_custom` via `gradio_client` — `scripts/gen_portrait_space.py` | free (ZeroGPU daily quota) | ~30 s/clip, only when new clips needed |
| Brand voice | Higgs Audio v3 clone — `audiocpp_cli --task clon`, voice pinned by `output/voiceovers/voice_reference.wav`, seed 11, Metal backend | free, local | **~40 s for all 9 lines** |
| Typographic cards | PIL — `scripts/gen_cards.py` + `gen_cards_dayNN.py` (fit-checked ≤1000 px, drawn vector arrows) | free, local | seconds |
| Assembly | ffmpeg + PIL captions — `scripts/assemble_video.py` (spec-driven) | free, local | minutes (run in background) |

**Format rules (Montage Presenter):** face never speaks; voice never plays over a face; pure typographic open; end-on-face smile (clip `03_cta_smile.mp4`) + follow/consult overlay; AI-presenter badge bottom-left throughout; 1080×1920; every claim resume-traced.

## 2. The workflow (per video, ~10 min active)

```bash
# 1. Script: 9 lines, hook → content beats → conviction → CTA, resume-traced
$EDITOR output/voiceovers/dayNN/lines.txt

# 2. VO: brand voice, ~40s on Metal (default max_tokens too low — keep 8192)
audiocpp_cli --task clon --model ~/Downloads/llmmodels/higgs-audio-v3-tts-4b-q8_0.gguf \
  --backend metal --threads $(sysctl -n hw.ncpu) --request-option seed=11 \
  --voice-ref output/voiceovers/voice_reference.wav \
  --reference-text "Database migrations — one hundred percent data integrity, every single one." \
  --session-option higgs_audio_tts.reference_prefill_mode=exact --max-tokens 8192 \
  --batch-text-file output/voiceovers/dayNN/lines.txt --out-dir output/voiceovers/dayNN

# 3. Validate + concat + timings: F0 check (all lines must be 85–125 Hz), then the
#    shared inline python: per-line ffprobe duration → concat demuxer → word_timings_dayNN.json

# 4. Cards: new beats as gen_cards_dayNN.py (copy the day-05+ template, not day-02's
#    pre-verifier style); reuse every_video / outro / badge / end_overlay / metric_* where possible

# 5. Spec: days/dayNN.json (beats anchor on the FIRST occurrence of a word in the script)

# 6. Gates, then assemble (background + poll — the compose stage can exceed 20 min under load):
nohup python3 scripts/assemble_video.py days/dayNN.json > /tmp/dayNN.log 2>&1 &
# … poll, then: ffmpeg -v error -i out.mp4 -f null -   (moov-atom integrity check)
```

## 3. Spec schema — `days/dayNN.json`

```json
{ "vo": "…/dayNN_higgs.wav", "timings": "…/word_timings_dayNN.json",
  "output": "output/final/dayNN_v1.mp4",
  "badge": "…/badge_ai_presenter.png", "end_overlay": "…/end_overlay.png",
  "face_clip": "…/03_cta_smile.mp4", "portrait_len": 3.5625,
  "beats": [{"anchor": null|"word", "kind": "card", "src": "…"}] }
```

## 3b. Fact source & re-audit rule

The single fact source is the **current résumé**, `~/Downloads/YeoChongHan.pdf`
(2026 version: ThoughtWorks, 3× AWS + Terraform Associate, Ivan Clicker on
Google Play). When that PDF changes:

1. Diff it against `src/data/site.js` **and** every `days/dayNN.json` script.
2. Anything the new résumé *contradicts* → re-render that video.
3. Anything it *adds* (new cert, new release, new role) → new script, and if an
   existing video understates a now-stronger claim, re-render it.
4. Update `docs/01` (facts), `docs/02` (calendar), `docs/03` (as-built scripts).

2026 pass: Day 4 re-rendered (3 tools → **4**, Ivan Clicker added; shared
`repos.png` updated), Day 5 re-rendered (Terraform Associate claim added).

## 4. Quality gates (all must pass before shipping)

1. **F0 band** — every line 85–125 Hz (male brand voice; >170 Hz = speaker drift, re-render).
2. **Card overflow** — no non-background pixel outside x∈[30,1050] below the brand stripe.
3. **Anchor existence** — every beat anchor present in that day's word timings (strip ALL punctuation; `?` bit us once).
4. **MP4 integrity** — moov atom present after assembly (`ffmpeg -v error -i … -f null -`).
5. **Manual watch** — user reviews the cut before post.

## 5. Hard-won lessons (do not re-learn these)

- **Voice = clone, not seed.** Seed pins sampling only; `--voice-ref` pins the speaker. The reference wav + its exact transcript ARE the brand voice — never delete `voice_reference.wav`.
- **`--batch-text-file` numbers outputs 1..N per batch** (not global line numbers) — into a per-day dir, always.
- **Helvetica lacks → and ↓** (tofu boxes on screen). Never put arrow glyphs in strings; draw vectors (`arrow_down()`) or use words.
- **The `fit()` ceiling is law** — Day-1's bug was a 1,996 px headline on a 1,080 px canvas. Every text call goes through it.
- **Assemble in background + poll.** The compose stage (many looped-PNG overlays) can exceed 20 min under load; a tool timeout mid-encode truncates the MP4 (no moov atom) — always integrity-check.
- **One job at a time** on local compute; models stay in `~/Downloads/llmmodels`, called in place.
- **ZeroGPU quota is daily** — 3 anonymous runs/day; the 3-clip batch-once set covers the whole calendar, so this rarely matters.
- Local Wan/ComfyUI/LatentSync-CPU measurements are in git history (`5ed1ccc`) if ever needed: CPU VAE decode ~42 s/frame, LatentSync ~30 h/11.5 s — that's why the Space won.

## 6. Future options (parked, not commitments)

- **LatentSync lip-sync via HF Space** (quota resets daily) — if a video ever needs a speaking face; Metal-local was measured viable (~15 s/frame) if 8 GB RAM is allowed.
- **Pixabay CC0 music bed at −18 dB** — one ffmpeg mix step, add to the spec when wanted.
- **EasyAnalytics / AEO Optim deep-dives** (Days 12, and pillar-B slots) — same repo-card pattern as Day 6.
- Weeks 2–4 topics: see the calendar in `docs/02` §3; production status tracked in `PLAN.md`.
