# CCAR-P Quest progress

## Done
- Forked from CCDV-P Quest and rebranded. Seven domains, 38 objectives, 190 items, 10 scenarios.
- Knowledge web (38 concepts), 7 book chapters, glossary (40 terms), 3 arcade decks, 3 incidents, 3 detective cases.
- English audio rendered for missions and book chapters. `next build` passes.

## Known flaws
- No Chinese audio yet (the v1.1-zh model was not available in the build container). Run `render_zh.py` locally.
- Concept analogies are one per domain and labelled illustrative. Concept traps have no Chinese text.
- Book chapters reuse the mission narration, not a separate overview text.
- Bank items (q10 and above) are not written yet.
- Mock exam draws from the 190 mission items only.

## Push procedure
Commit in the working copy, then push to https://github.com/llmlocalai/ccarp-quest. Vercel project: llmlocalais-projects/ccarp-quest.
