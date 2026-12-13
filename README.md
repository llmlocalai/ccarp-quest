# CCAR-P Quest

Study app for the Claude Certified Architect Professional (CCAR-P) exam. It mirrors the structure of CCDV-P Quest and uses a multi-scenario "Architect Studio" theme built on ten production scenarios (S1 to S10).

Exam facts used here: 63 items, 120 minutes, pass at 720 of 1000, code CCAR-P. Seven domains (weights D1 17, D2 13, D3 19, D4 16, D5 14, D6 14, D7 7) and 38 objectives.

## Stack
Next.js 16 static export, React 19, zustand, ts-fsrs, motion. Optional GitHub sign-in and Neon sync (tables answer_attempt, mock_attempt).

## Content
- `content/objectives/<id>.json`: 38 missions with sections, rules, traps, scene, bilingual narration, cards.
- `content/items/D*.json`: 190 scenario-anchored items (5 per objective).
- `content/scenarios.json`, `glossary.json`, `arcade.json`, `incidents/`, `detective.json`, `knowledge-map.json`, `concepts/`, `book/`.
- `content/domains.ts`: domain weights, mock blueprint, misconceptions M1 to M12.

Authoring: `scripts/author/d1.py` to `d7.py` write objectives and items. `gen_data.py` derives the knowledge map, chains and book from the objectives. `gen_play.py` writes glossary, arcade, incidents and detective cases. `validate.py` checks structure and the no em-dash rule.

## Audio
`scripts/tts/render.py` and `render_book.py` render English with Kokoro af_heart. `render_zh.py` and `render_concepts.py` need `kokoro-v1.1-zh.onnx` and `voices-v1.1-zh.bin` (not in the repo). Without audio files the browser falls back to speech synthesis.

## Run
`npm install`, then `npm run dev` or `npx next build`.
