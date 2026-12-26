# Reverse Engineer — "Why Samurai Feared The Flying Thunder" (Ricks Clips)

Repo used: kelano86/reverse-video (MIT) — fetch.py + measure.py
(light run: --stems off --ocr off --model tiny; music/SFX split not measured)
Reference video kept private in work/ — do not publish frames/transcript.
Style only: our story, characters and voice stay original.

## Measured numbers
- 1080x1920, 30 fps, 59.1 s, views 2,101,349 at fetch (2026-12-26)
- Speech: 213 words, 216 wpm overall / 223 wpm while talking, talking 96.8%
  of the time, first word at 0.0 s, 12 words in first 3 s
- Pauses: median 0.32 s, longest 0.46 s, none over 0.7 s
- Loudness: -14.1 LUFS integrated, true peak -2.0 dBFS
- Shots: only 15 detected shots / 14 cuts (14.2 cuts/min), median shot
  3.33 s — but three long continuous camera flights of 11.6 s, 12.7 s and
  9.2 s inside which the composition changes every ~2 s without a cut
- First cut at 0.83 s; last quarter pace jumps to 1.8 s/shot (payoff)
- Camera moving ~92% of the time; 9 snap zooms inside shots
- Palette: #30384E 28%, #352E31 28%, #776866 11%, #633F2D 11%,
  #5F6E91 8%, #B17840 5% — deep blue night + warm brown/orange firelight
- Brightness 0.301 (dark video), saturation 0.351

## Script formula (beat map, paraphrased)
1. 0.0-3.8 s HOOK paradox: hero rolls a bomb into enemy camp but makes
   sure it will NOT explode. Curiosity gap in line 1, no intro.
2. 3.8-8.2 s STAKES: huge enemy army, attack at sunrise (number + deadline).
3. 8.7-15.5 s PUT-DOWN dialogue: captain rejects the idea, throws it back,
   one quoted line with mouth acting.
4. 15.8-24.4 s ACTION REPEAT: hero sneaks out, rolls it in, guards dive —
   then nothing happens (anticlimax gag).
5. 24.9-41.0 s ESCALATION: one guy shakes it, sealed shut, sword snaps,
   whole camp bets on cracking it open, swings keep failing.
6. 41.2 s QUESTION, 42-53.8 s MECHANISM REVEAL (71-91%): oversized
   cutaway prop shows the slow fuse spool; explanation is visual, not text.
7. 54-59.1 s PAYOFF: biggest guy raises hammer, explosion fills frame,
   final wide of mushroom cloud + two watchers. No CTA, ends on payoff.

## Character (seen, frame-checked)
- Big white round head, slightly wider than tall, thick near-black brush
  outline heavier at bottom, face stays pure white/unlit in every scene
- Heavy brows always visible, tall oval or half-lidded eyes, tiny mouth;
  expressions swap in 1 frame (deadpan, smug, shock, grin, sleepy)
- SHORT trapezoid/pear body with DETAILED painted costume: armor bands,
  stitching dots, belt, emblem, layered robe, gold chains — never plain
- VERY LONG thin stick legs (legs are ~40-45% of total height), thin stick
  arms, small dark ball hands, tiny shoe ovals
- Head ~25% of total character height; hats sit ON the crown

## Set / lighting (seen)
- True 3D low-poly set: tents, tables, barrels, campfire, torches, grass,
  dirt, city wall, mountains, big moon, cloudy night sky
- Warm orange fire/torch pools against deep blue night; violet-brown
  shadows, never grey; foreground grass/props occlude frame edges
- Painted textures, ink outlines on props, soft DOF, contact blob shadows
- Alive: fire flames, sparks, smoke columns, clouds, lightning FX,
  explosion; sky lightens toward sunrise at the end (time passing)

## Camera / editing (measured + seen)
- One continuous camera flight, not cut-cut-cut: push-in, pull-back,
  orbit-ish arcs, tilt, slight roll, foreground parallax wipes
- New composition every ~2.1 s via camera; hard cut mainly for place
  change or payoff; scale alternates macro prop -> wide -> face
- Wide FOV feel: ground plane stretches, foreground prop huge, character
  readable at 25-50% of frame height in story shots
- Something new every ~0.5 s: action on the stressed word, expression
  swap, reactor in background, prop FX, camera move landing on noun

## Captions (seen)
- 1-2 words at a time (rarely 3), white bold rounded font, black outline
- Centred around y=65-72% of frame height, modest size (~4% of height),
  small pop on entry; never a black band, never yellow

## Why our samples did not match (gap list)
1. Character body too big/boxy, legs too short, costume plain
2. Background flat/empty, no foreground layer, no painted texture detail
3. Camera static or cut-based, no continuous flight/parallax
4. Lighting flat, no warm pool vs cool night contrast, face tinted
5. Captions too big / yellow highlight
6. No crowd reactors, no prop FX, expression changes too slow
7. Script pace slower, pauses longer than 0.46 s max here

## Ditto recipe for our videos (original story/voice)
- Script 200-215 words per 59 s clip (or scale), hook paradox line 1,
  stakes with number+deadline by 8 s, put-down dialogue, anticlimax,
  escalation x3, question at ~70%, visual mechanism reveal, payoff last
  2 s, no CTA inside clip (subscribe line only if user asks, at very end)
- Voice tightened: pauses <=0.45 s, -14 LUFS, peak -2 dBTP
- Build set once in three.js with foreground/mid/background, warm key +
  cool fill, painted textures; character card with long legs + detailed
  costume; camera flight path planned per line, composition change ~2 s
- Captions 1-2 words, white, y~68%, sync to word timestamps
- QA: contact sheet every 0.25 s vs this spec; motion in every 0.5 s
  window; no repeated/looped frames; sample 10 s approved before full
