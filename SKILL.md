---
name: stickman-ricks
description: >-
  Video-making skill for ditto-style animated comedy explainer Shorts and
  videos (Ricks Clips reference style): drawn stick characters (black outline per body perspective, cylindrical shading) inside a detailed
  three.js 3D set, continuous camera flight with roll drift, warm-vs-cool
  lighting, detailed background objects and grass, 1-2 word captions,
  measured script beat formula. Use when the user asks to make such a
  clip/video, reverse-engineer a reference Short, or build in this style.
  Works in Muse, Claude Code, Codex and Antigravity.
---

# Ditto Animated Shorts — Reverse-Engineered Style Skill

User instruction (2026-12-26): "mujhe ditto aisa banana hai" / "ab is reversed
engineer file ko aisi video ke liye skill bana de, camera aur jo bhi hai isme
sab daal". This skill is built from the measured teardown of the reference
Short the user supplied (Ricks Clips, "Why Samurai Feared The Flying
Thunder", 59.1 s), reverse-engineered with the kelano86/reverse-video repo
(MIT) plus frame-by-frame contact-sheet reading. Full teardown:
`~/workspace/reverse-engineer/teardowns/ricksclips-flying-thunder/teardown.md`.
Reference video/frames/transcript stay private in that folder's `work/` —
never publish, upload or copy them. Style traits are matched ditto; story,
characters, outfits, jokes and voice are always our own originals.

Where this skill's measured numbers differ from the older
`ricks_comedy_explainer` skill (OMNIVISION-based), THIS skill wins for
"ditto aisa" videos: head shape, leg length, caption size/words, camera
flight and script pace below are measured from the actual reference.

## 0. Reference video (MANDATORY — check before every build)
**Reference:** https://youtube.com/shorts/R-mWVMM-LAs
"Why Samurai Feared The Flying Thunder" — Ricks Clips, 59.1 s, 1080x1920, 30 fps.
Local private analysis copies (never publish/upload/share these):
- Teardown: `~/workspace/reverse-engineer/teardowns/ricksclips-flying-thunder/teardown.md`
- Contact sheets every 0.25 s: `~/workspace/reverse-engineer/teardowns/ricksclips-flying-thunder/work/img/sheet_01.jpg` … `sheet_05.jpg`
- Hook sheet: `.../work/img/hook_5s.jpg`, palette: `.../work/img/palette.jpg`,
  pacing map: `.../work/img/pacing_map.png`, numbers: `.../work/summary.md`

Before designing cast, set, lighting or camera for ANY ditto video:
open the reference link (or the contact sheets) and re-check the exact
timestamps below. Then compare our stills side-by-side with the reference
at the same size. If a trait below is missing in our frame, it is not
ditto yet — fix it before rendering, not after delivery.

### Timestamp guide — what to copy (style trait) from where
| Time | Look at this | Trait to match |
|---|---|---|
| 0:00-0:01 | Hero close, lantern top-left, grass foreground | Character proportions: big white round head, short detailed body, very long stick legs; foreground occluder in frame 0 |
| 0:01-0:02 | Bomb rolls away, camera follows low | Camera follow-the-object, ground plane stretch, wide FOV |
| 0:02-0:04 | Campfire wide, guards around fire | Lighting: warm orange fire pool vs deep blue night, moon, tents in layers |
| 0:04-0:06 | Aerial pull-back over whole camp/city | Camera pull-back reveal + tilt, scale beat, composition change without cut |
| 0:06-0:09 | Hero on city wall, moon behind | Medium framing, face pure white against dark sky, rim/standout |
| 0:09-0:12 | Tent interior, captain enters frame | Camera flight through space into interior, warm interior light, patterned rug/furniture detail |
| 0:12-0:16 | Captain close, dialogue, hero subdued | Face acting: brows, half-lidded eyes, mouth on quoted line, reaction timing |
| 0:16-0:19 | Captain sleeps, hero sneaks through gate | Corridor lighting, hanging lamps, depth layers, sneak acting |
| 0:20-0:24 | Guards dive for cover at campfire | Crowd reactors, chain reaction stagger, anticlimax stillness |
| 0:24-0:32 | One guy creeps, picks up, shakes, sealed | Camera slow orbit/push around one character, expression swaps every 0.3-0.8 s, background peekers |
| 0:32-0:35 | Sword whack, blade snaps, sparks | Impact tiers, prop FX, snap timing on stressed word |
| 0:35-0:39 | Whole camp betting, gold tray macro | Crowd density, macro prop push-in, glossy gold highlight, costume detail close-up |
| 0:39-0:44 | Swings fail, conical-hat guy, lightning | Scale contrast (huge foreground vs tiny background), lightning FX on name reveal |
| 0:44-0:48 | Bomb opens, spool cutaway floats apart | Mechanism reveal shot: oversized prop, parts separated, sparks |
| 0:48-0:54 | Fuse creeping macro, ground cracks, pull-back | Macro-to-wide camera, fuse glow, time-passing light shift |
| 0:54-0:57 | Biggest guy, antler helmet, sunrise | Payoff staging: hero centre, flankers as audience, daylight grade shift |
| 0:57-0:59 | Explosion flash, mushroom cloud wide | One white/orange flash, final wide held, end on payoff, no CTA |

### Camera rolling — reference behaviour to reproduce
- The camera almost never stops: slow **roll drift (±2-4°)** while pushing,
  pulling or arcing; horizon tilts gently, never locked level for long.
- Long flights, not cuts: 0:01-0:12 is effectively one journey
  (bomb -> campfire -> aerial -> wall -> tent) with composition changing
  every ~2 s. 0:20-0:32 orbits/pushes around the campfire guy.
  0:38 macro push into gold tray. 0:44-0:48 orbits the opening prop.
  0:53-0:54 pulls back from cracked ground to whole camp.
- Every move: ease in, one speed peak, ease out (bell), landing on the
  stressed noun. Foreground objects wipe past the lens during flight.
- Check our sample against this: if the horizon is dead level and the
  frame is parked for >0.5 s, it does not match the reference.

### Lighting — reference behaviour to reproduce
- Night base `#30384E` blue; every warm source (lantern 0:00, campfire
  0:02, tent lamps 0:09, torches 0:35) makes a visible orange pool on
  ground/faces of props, with halo. Shadows stay violet-brown, not grey.
- Face is always pure white, untouched by fire/moon light (0:06 wall,
  0:12 captain, 0:28 close-up) — render character cards unlit.
- Light tells time: deep night -> pale dawn 0:54 -> bright explosion
  0:57. Plan one grade shift across the clip, not one flat grade.
- Lightning 0:43 and explosion 0:57 are the only white-flash moments.

### Character — reference behaviour to reproduce
- **Face and clothes read 3D, not flat (user, 2026-12-26: "reference clip
  me jo character ke kapde aur chehra 3d hai wo skill me add kar")**:
  check 0:00 hero, 0:12 captain armor, 0:38 gold-tray guy, 0:54 biggest
  guy. **Body/clothes are CYLINDRICAL (user clarified 2026-12-26:
  "lambai zyada hai ya nahi ye to pata nahi lekin cylindrical type
  dikhte hai")**: torso reads as a rounded cylinder, not a flat board —
  curved sides, shading wrapping around (bright centre strip -> midtone
  -> dark violet-brown edges), bands/hem curving like rings around the
  cylinder, sleeves as small cylinders. Length below waist varies by
  outfit; the cylindrical volume is the must-match trait
  (0:00 hero, 0:12 captain, 0:40 conical-hat, 0:54 biggest guy).
  Head is a round volume: white centre, soft crescent shade on one
  side, thick outline heavier at bottom, hat is a shaded dome sitting on
  the sphere. Costume is layered volume: raised armor/robe bands with
  top highlight and bottom shadow, side shading gradient (light side ->
  dark side), folds, belt/sash with buckle, raised circular emblem,
  puffy sleeves, stitching dots on the bands. One flat colour fill with
  no shading = mismatch, even if proportions are right.
- Cast changes per story, proportions never change: head ~25%, body ~30%,
  legs ~40-45% of height (check 0:00 hero, 0:26 guy, 0:54 biggest guy).
- Costume detail at close range: armor bands, stitching dots, belt,
  emblem, chains, layered robe (0:12 captain, 0:38 gold-tray guy).
- Hats sit on crown, brows visible under brim (0:40 conical hat,
  0:54 antler helmet). Expressions swap in 1 frame; crowd reacts behind.

## When to use
- Any clip/video the user wants "ditto / ekdam reference jaisa" in this
  code-drawn stick-character-in-3D-world comedy explainer style.
- New reference link given: reverse-engineer it first (section 1), update
  the numbers, then build. Never guess the style from memory.
- Reply in simple Roman Hinglish. Downloads/rendering on Muse's machine do
  not use the user's data — say so upfront.
- Sample-first always: 10 s sample + stills approved before full render.
  Silence is not approval. Nothing uploaded without explicit approval.

## 1. Reverse-engineer any new reference (repo method)
Repo: `~/workspace/reverse-engineer/reverse-video-repo` (kelano86/reverse-video,
MIT, already cloned). Light venv: `~/workspace/reverse-engineer/.venv`
(numpy, pillow, opencv-headless, faster-whisper, yt-dlp; node on PATH).
```
.venv/bin/python -I reverse-video-repo/scripts/fetch.py "<url>" teardowns/<slug>/work
.venv/bin/python -I reverse-video-repo/scripts/measure.py teardowns/<slug>/work --stems off --ocr off --model tiny --lang en
```
- fetch needs node for YouTube; no cookies without asking the user first.
- measure writes summary.md (hard numbers), measures.json, transcript.txt,
  img/ contact sheets every 0.25 s, hook sheet, palette, pacing map.
- Read summary.md whole, then EVERY contact sheet. Numbers first, eyes
  second: cuts/camera/pace from numbers; character/set/caption from frames.
- Full run (music/SFX split, OCR captions) needs torch/demucs/rapidocr —
  heavy (~3 GB models); only install if the user asks for that depth.
- Write teardown.md + update this skill's numbers if they moved.

## 2. Format (measured)
- Vertical 1080x1920 (9:16), 30 fps, clip 55-60 s target.
- Light phone-playable file first (<15 MB clip); master kept separately.
- Long video: same engine/style, horizontal 1920x1080, 4-5 min, chapters
  each following the same beat formula; subscribe line only at the very
  end and only if the user asks.

## 3. Script formula (measured beat map — the retention engine)
Reference: 213 words / 59.1 s = 216 wpm overall, 223 wpm while talking,
talking 96.8% of the time, first word at 0.0 s, 12 words in first 3 s,
14 sentences averaging 15.2 words, 1 question.
Scale: ~3.6 words/second of clip. 59 s ≈ 210 words; 45 s ≈ 160 words.
Hinglish narration: count spoken words the same way, keep the pace.

Beats, in order, with timing as % of clip:
1. **Hook paradox (0-6%)**: hero does something that sounds wrong/backwards.
   Line 1 is the curiosity gap. No intro, no "aaj hum dekhenge".
2. **Stakes (6-14%)**: one big number + one deadline. "You see..." energy.
3. **Put-down (14-26%)**: an authority rejects the idea; ONE quoted dialogue
   line, mouth acting on that line only.
4. **Action repeat + anticlimax (26-41%)**: hero does it anyway; big
   reaction build-up, then nothing happens. The pause gag.
5. **Escalation x3 (41-69%)**: strangers/crowd get obsessed; each attempt
   fails funnier (shake it, sword snaps, betting crowd, swings).
6. **Question (~70%)**: narrator asks what the viewer is asking.
7. **Mechanism reveal (71-91%)**: oversized cutaway prop shows HOW it
   works, visually, while narration explains in one analogy.
8. **Payoff (91-100%)**: biggest character, final action, explosion-scale
   visual payoff, last wide held ~1 s. No CTA inside the clip.
- Every noun and verb in narration gets a visual on that word.
- Comedy from situation/escalation, not dialogue jokes. Mythology stays
  respectful; fact-check claims; mark popular retellings as such.
- Deliver script + shot list before building: per beat — line, set,
  characters, action on stressed word, expression, camera move, caption.

## 4. Voice (user supplies it)
- Send dialogue as copy-paste Devanagari chunks; user returns ElevenLabs
  voice, same narrator every time. Never clone/extract a creator's voice.
- Edit: tighten every pause to **<=0.45 s** (reference median 0.32 s,
  longest 0.46 s, none over 0.7 s), normalize **-14 LUFS**, true peak
  **-2 dBTP**. Never speed voice >3%; retime shots to the voice.
- Word timestamps on edited audio (faster-whisper). Voice is master clock:
  shots, gags, captions, camera landings anchor to words, key action
  within ±1-2 frames of its stressed word.
- Expressive pitch/speed variation, flowing, never flat stop-start TTS.

## 5. Character spec (seen frame-by-frame — where our samples failed)
Proportions of total character height: **head ~25%, body ~30%, legs
~40-45%**. The long legs are the signature; short legs = instant mismatch.
- **Head**: big white round head, slightly **wider than tall**, no nose
  (tiny nose mark only if identity needs it). Thick near-black brown brush
  outline (~5-6% of head width), heavier at the bottom. Never thin line.
- **Face (3D read)**: pure paper-white and **unlit** in every scene —
  scene light, grade and shadows never tint it; BUT the head is a round
  3D volume, not a flat circle: fixed soft crescent shade on one side
  (lavender/violet, ~30% opacity), brighter centre-left highlight zone,
  outline heavier at bottom, slight glow. Cheeks/jaw implied by shading,
  never a flat white disc. Reference: 0:06 wall close, 0:12 captain,
  0:28 shake close-up, 0:54 biggest guy. Heavy brows always visible, high on forehead. Eyes: tall
  dark ovals default; half-lidded flat eyes for smug/angry; white rings
  with dot pupils for shock; `><` laugh; dash eyes blink/sleepy. Mouth:
  tiny line default, wide D-grin with tooth row, open oval shock, frown.
  Expression swaps in **1 frame**, meaningful change every 0.3-0.8 s in
  action beats; eyes dart; mouth moves only on quoted dialogue.
- **Body / clothes (3D read, CYLINDRICAL)**: SHORT trapezoid/pear
  silhouette but the torso is a rounded CYLINDER — sides curve, shading
  wraps around it (highlight strip centre-left, midtone, dark
  violet-brown at both edges), horizontal bands and hem curve downward
  at centre like rings on a cylinder, belt/emblem sit on the curved
  surface, sleeves are small shaded cylinders. Clothes may fall below
  the waist (robe/kurta/coat/armor skirt per story); length is outfit
  choice, cylindrical volume is mandatory. Clothes with
  DETAIL and VOLUME — armor/robe bands are raised strips (highlight line
  on top edge, shadow under each band), side shading gradient across the
  torso (light centre -> dark violet-brown side), folds/creases, belt/
  sash with buckle, raised circular emblem with its own highlight,
  layered collar, gold chain, pockets with shadow, puffy volumetric
  sleeves, stitching dots. Hat/cap is a shaded dome (highlight + side
  shade + brim shadow on forehead), never a flat shape. Reference:
  0:12 captain armor bands, 0:35 orange armor, 0:38 costume close-up,
  0:54 segmented armor. Plain flat single-colour body = fail.
  One accent colour per character, palette locked across all frames,
  original outfits designed fresh per video, never reuse old cast.
- **Limbs**: VERY LONG thin stick legs, thin stick arms (dark ink, ~4-5%
  of head width), small dark ball hands (~10-12% of head width), tiny dark
  shoe ovals. Walk = leg swing + body tilt/bob + translation, stance foot
  planted, cycle ~0.53 s; idle = blink + tiny sway, never trembling.
- **Hats/hair**: sit ON the crown, worn not floating, brows show under
  brim. Identity props (mukut, tail, ears) only when character needs them.
  **Canvas padding rule (user caught 2026-12-26: "sar pe tope cut kyun
  rahe hai")**: character canvas must have top padding so cap dome, button
  and brim are FULLY inside the canvas with margin — head centre low
  enough that hat top y > 8px. Check every still: cut/flat hat = fail,
  re-render before delivery.
- **Grounding**: dark blob/contact shadow under feet + cast shadow in
  scene; character never melts into set — face-vs-background contrast
  high, dark pool/rim behind figure when background is bright.
- **Acting**: anticipation 4-6 f -> action ~6 f ease-out -> overshoot ->
  settle 8-10 f; eyes open 1 f before gesture; other characters react
  6-9 f later, background chain reactions staggered. Pose pop-then-settle
  (1 f snap, 6-8 f spring). No breathing loops, no beat-pulse jitter.
- **No floating objects — koi cheez hawa mein nahi (user, 2026-12-26:
  "koi bhi cheez hawa me na aaye jaise ball throw karne se pehle hawa me
  thi")**: every prop is held in a hand, resting on ground/table, hanging
  from a visible support, or in a real thrown arc that STARTS from the
  thrower's hand with wind-up, gravity curve and landing/bounce. Ball
  appears in bowler's hand first, then release -> arc -> bounce/hit.
  Feet stay grounded (contact shadow), flags on poles/ropes, lamps on
  posts/hooks, signs on walls. Floating prop, mid-air spawn, or object
  without support/contact = QA fail, check every still.
- **Real action mechanics — khel/action jaise asal mein hota hai
  (user, 2026-12-26: "bat ball kaise khelte hai, jhuke ya phir itni
  uppar ball aati aur itne uppar bat pakad rakha hai")**: poses follow
  real body mechanics. Cricket batting: jhuka hua stance (knees bent,
  lean forward, side-on), bat NEeche zameen/stump ke paas tap-tap, ball
  par nazar, backlift phir swing; ball tapka kha kar ghutne-kamar ki
  unchai par aati hai, sir ke upar nahi (jab tak bouncer na ho). Bowling:
  run-up, haath ka poora ghoomna, release sabse unche point se. Isi
  tarah har action — daudna, kudna, uthana, ladna — asal sharir ki
  harkat se, hawa mein latke pose se nahi. Galat unchai/pose = QA fail.
- **Left/right side view (user, 2026-12-26: "jab character ki left side
  se dikhta hai to kaisa dikhta hai ye bhi dekh lo")** — checked reference
  0:26 / 0:32 / 0:34 and ref2 0:25 / 0:38: side view is a 3/4 cheat, NOT
  true profile. Head stays round/wide, no nose; both eyes + brows +
  mouth shift toward the leading/front edge and compress; hair/hat patch
  sits top-back; black outline thickest on back + bottom curve, thinner
  on front; body cylinder narrows, costume bands wrap and foreshorten,
  sash/emblem slide to front edge; near arm from shoulder centre, far
  arm partly hidden; legs stride front/back. Draw views per character: front, 3/4-left, 3/4-right, side-left,
  side-right, back. Left and right are mirror cheats (face shifts to
  leading edge either way, outline thick on back curve) BUT costume
  asymmetry stays consistent (sash diagonal direction, emblem side,
  hair part, hat pin) — mirror the pose, not the outfit details.
  Back view: no face, hair/hat back, costume back bands, outline full
  contour (reference 0:12 bow). Swap/interpolate by facing; never rotate
  a front drawing flat. Both side stills checked against reference.
- **Body close look (checked 0:28 front / 0:32 side / 0:12 back)**:
  body chhoti trapezoid cylinder, sir se patli, gardan nahi — sir seedha
  kandhon par; kandhe dhalan wale; kapde par aadi katarein/band golai
  mein ghumte hue, un par bindu/silai ki detail; kinare ghumavdaar kaali
  outline, side par gehri shading, beech mein halki roshni; neeche
  kinari/fringe; baahen kandhon ke side se patli kaali teeli, haath chhoti
  kaali goli; pair bahut lambe patle, body kul unchai ka ~30%, sir ~25%,
  pair ~45%. Side se body aur patli, aage jhuki; peeche se band + sash
  ki aadi patti, chehra nahi.
- **Body left/right (user: "ye sab bhi add karo", checked 0:26/0:34)**:
  side se body saamne se patli cylinder; aage wala kinara seedha sa
  (chhaati), peeche wala kinara gol ubhra, black outline peeth par sabse
  moti; costume band side mein sikudte hain, bindu/silai kinaron par
  paas-paas, beech mein khule (foreshortening = golai); collar V aage
  kinare ki taraf; paas wali baanh body ke upar se, dusri peeche chhupi;
  hem golai mein ghumti; pair stride mein; kamar ki latki cheez side ke
  hisaab se aage/peeche. Left/right mirror, costume pehchan consistent.
- **Facing / gaze / perspective (user, 2026-12-26: "jab bat se ball
  marega to uski back dikhegi na ki wo camera ki taraf dekhega")**:
  character hamesha action ki taraf munh rakhega, camera ki taraf nahi.
  Batsman bowler/ball ki taraf dekhega; camera uske peeche-side se aayega
  to shot marte waqt peeth/3-4 back dikhegi, follow-through mein shareer
  ghoomega. Nazar ball/prop par, expression side/back view mein bhi
  padhna chahiye (brow/mouth leading edge par). Camera angle kahani ke
  perspective se chuno — peeche se, side se, upar se — character ko
  camera ke liye ghumana galat hai. Har action mein pehle facing likho:
  kaun kiski taraf dekh raha hai, camera kahan hai.
- **Character design decision (user, 2026-12-26: "uska baal hoga ya
  nahi, kapde kaise honge, ye sab")**: video se pehle har character ka
  DESIGN CARD banao aur look sheet ke saath dikhao: naam, umar/role,
  baal hoga ya nahi + baal style ya topi/pagdi/mukut, kapde type + rang
  (palette lock), band/sash/emblem/belt, joote, expression set (default,
  khushi, gussa, hairani, darr), pehchan wali cheez/prop. User jo bataye
  wahi rakho; jo na bataye wo kahani, jagah, samay aur samaj ke hisaab se
  khud decide karo (gali ka ladka = cap+kurta, raja = mukut+pagdi,
  sipahi = armor) aur card mein likh kar dikhao — chup chaap assume
  mat karo. Design hamesha original, reference character ki copy nahi
  (baal/topi/kapde apne). Look sheet (6 view: front, 3/4 L/R, side L/R,
  back) user pass kare tabhi sample/video; design badle to sheet dobara.
- **Wicket/field position (user, 2026-12-26: "wicket ke piche khada
  hai")**: batsman stumps ke SAAMNE crease par khada hota hai, stumps
  uske peeche (bowler se door wali taraf), bat stumps ke paas neeche.
  Bowler dusre sire se, wicket-keeper stumps ke peeche, fielder apni
  jagah par. Koi bhi khel/scene mein har character ki sahi jagah pehle
  map par likho (kaun kahan khada, kiski taraf munh), galat jagah =
  QA fail. Yehi niyam har scene par: darwaza, table, gaadi, dukaan —
  cheezon ke aage-peeche ka sahi sambandh.
- **Crowd**: extras matter — 3+ characters on screen often, reactors
  lean/laugh/fall in background. A lone character in empty set = fail.

## 6. Set / world (true 3D, detailed, alive)
- Code-drawn 2D character cards (billboards, always facing camera) inside
  a **true three.js 3D set**. Flat image background = delivery-blocking.
- Layered depth every shot: **foreground occluders** (grass, props, door
  frame, huge hero prop at frame edge) + midground action + background
  (tents/houses, trees, mountains, sky, moon/sun). Parallax between
  layers during camera flight is mandatory.
- Painted textures (3-5 tones, worn edges), ink outlines on props,
  bevelled edges, joints/mouldings: 12-20 small details per shot (user 2026-12-26:
  'objects aur background mein bhi detailing aur karo').
  Props are hero objects: oversized, shaded, glossy highlights on
  metal/glass/lacquer (2-5% of pixels near-white shine).
- **Background objects are DETAILED, never plain colour-filled shapes
  standing in a row (user, 2026-12-26: "character ke alawa jo objects
  background things detailed hai, sirf rang bhare hue shapes khade nahi
  hai, wahi three.js se theek rehta hai")**: every tent/house/tree/
  barrel/table/wall has its own construction — roof + walls + door +
  window glow + trim, wood planks + hoops + nails, leaves clusters +
  trunk shading, stone courses, hanging lamps, signs, crates, fences.
  Shading wraps each object (lit side / shadow side), contact shadow
  grounds it, texture breaks every big surface. A plain coloured box,
  cone or cylinder with nothing on it = QA fail. This is exactly why
  the set is built in three.js geometry + painted CanvasTextures, not
  flat shapes. Reference: 0:02 camp tents+tables+fire, 0:06 city wall,
  0:09 tent interior furniture/rug, 0:35 torches/barrels, 0:44 prop
  cutaway detail.
- **Detail density (aur detailing)**: har shot mein chhoti cheezon ki
  bheed — bartan, tokri, rassi, keel, board/sign, kapde latke, diya/lamp,
  patthar, lakdi ke tukde, paudhe, khidki ke parde, chhat ki tile, deewar
  ki eent/patthar katarein, zameen par nishan. Background ki har badi
  satah par texture + 2-3 chhoti cheezein; khaali satah dikhi to detail
  add karo. Foreground mein 2-3 bade detailed object, midground mein
  kahani ke prop, background mein poori basti/camp ki gehrai.
- **Grass / ground like reference (user, 2026-12-26: "grass reference
  jaisi, object waisa, sab kuch waisa")**: foreground grass tufts —
  clusters of thin tapered blades/spikes in 2-3 greens, taller at frame
  edges, swaying slightly, occluding feet/props for depth; dirt ground
  with painted texture (patches, stones, wheel/foot marks), path edges
  defined, scattered small rocks/plants. Never a flat green/brown plane.
  Reference: 0:00 foreground grass + dirt, 0:02 camp ground, 0:20
  campfire clearing, 0:54 cracked ground. In three.js: instanced blade
  cones/cards + textured ground plane + scattered detail meshes.
- **Sab kuch waisa (everything ditto)**: grass, objects, character,
  lighting, camera — every visible element is checked against the
  reference timestamp guide (section 0) before delivery; "close enough"
  on any element is a fail the user will spot.
- **Alive checklist per set (3-4 minimum)**: fire flames + sparks, smoke
  columns, drifting clouds, birds, flags/signs swaying, lamp flicker,
  dust/pollen in light, background people. Zero background motion =
  unfinished. Subtle, no obvious short loops, no repeated frames.
- One **cutaway/mechanism shot** per clip: oversized prop opens up,
  parts float apart, sparks/glow show the working (the reveal beat).
- In-world signs/labels 3-6 per video carrying a joke or fact; never a
  sign that spoilers the reveal before its line.
- Sets built once as reusable functions (world builder, cast builder),
  reused across videos; closed sets so no wall ends show in camera path.

## 7. Lighting / colour / grade (measured)
Reference palette: `#30384E` 28%, `#352E31` 28%, `#776866` 11%,
`#633F2D` 11%, `#5F6E91` 8%, `#B17840` 5%. Brightness 0.301 (dark,
cinematic), saturation 0.351. Night version = deep blue world + warm
orange fire pools. Day version keeps the same logic: warm key, cool fill.
- One warm key light + cool fill; lamps/fire = bright core, halo, warm
  pool on floor/ground around them.
- Shadows violet-indigo/brown, saturated, **never grey or blue-black**.
- Depth cueing: darker foreground framing, lit figure, lighter cooler
  background; haze only by distance. Sky/light can shift across the
  clip to show time passing (night -> sunrise in reference).
- Grade: one global grade only (contrast up, warm gain, saturation up,
  shadows without blue); ACES/Neutral tone mapping, sRGB out. Face fill
  stays paper-white through the grade (render cards unlit).
- Flat lighting, one-colour wash, or face tinted by scene = fail.

## 8. Camera (measured — the #1 ditto ingredient)
Reference: only 15 shots / 14 cuts in 59 s (14.2 cuts/min, median shot
3.33 s), first cut at 0.83 s, camera moving ~92% of the time, 9 snap
zooms, long continuous flights of 11.6 s / 12.7 s / 9.2 s. It is ONE
continuous camera flight, not cut-cut-cut.
- **Composition changes every ~2.1 s via camera**, not cuts: fast eased
  move (0.3-0.6 s) into each new composition, then slow drift with a
  little roll. Never park; longest dead rest ~0.5 s; while action is the
  show, keep a slow push (+0.07 to +0.13% zoom/frame).
- **Move vocabulary**: push-in (far -> close, figure 15% -> 45% of frame
  height), pull-back reveal, arc/orbit around subject, tilt-up reveal,
  follow-the-object, foreground wipe (pass a prop/grass/doorframe),
  push-through (door, window, into the prop), look-through iris,
  macro-prop -> pull back to character, speed whip with motion blur on
  place change. Moving dissolves 6-10 f when needed. Hard cuts <=2-3 per
  clip, on a word onset, for place change or payoff only.
- **Bell easing**: every move eases in, ONE speed peak, eases out
  (22-74 f). Push-in arrives fast then settles. Snap zoom accent at most
  1 frame of +1.7-2.7% on a real impact; no shake (p90 ~0).
- **Framing**: story shots full figure 25-50% of frame height, floor and
  surroundings visible; dialogue figure 34-44%, head 15-28% of width;
  hook protagonist readable in frame 0 (25-60% height), one thing to
  look at. Face fills at most ~60% of frame width. Never a hat-only or
  empty establishing frame; no shot without a character (or macro of the
  prop the narrator names, then pull back to a character).
- **Angles**: high angle = situation/place/scale, low angle = physical
  feat/power, eye height = reactions. Alternate scale macro -> wide ->
  face; never two medium shots in a row.
- **Lens feel**: wide FOV (vertical ~85-100 in close flight sections,
  narrower ~45-70 for wides), strong perspective: ground plane stretches,
  foreground prop huge. Slight roll drift (~±2-4°) during flight.
  9:16 math: keep two-shots within ±0.5-0.7 m of look point at 2-4 m.
- **Frame safety — kuch kata hua nahi (user, 2026-12-26: "cheezein cut
  kyun rahi hai, proper bana")**: characters, hero props and faces stay
  FULLY inside the frame with margin in every frame; camera path and
  character placement are planned so nobody drifts half out at an edge.
  Only deliberate foreground occluders (grass tufts, door frame edge)
  may touch the border, and they must read as foreground, never as a
  half-cut character/object. Check all four edges of every still and
  the full flight: unintended cut = fail, fix camera/placement, re-render.
- **Landing rule**: the big move IS the reveal and lands on the key noun
  of the line. Camera plan is written per line in the shot list before
  rendering: start framing, move type, landing word, end framing.

## 9. Editing / motion layers
Something moves EVERY frame; something new every ~0.5 s. Stack at least
4 of these 7 layers in every shot, always A or D, plus F and G:
A story action on the word, B face (expression/eye darts), C body idle
(sway, fidget, prop handling), D reactors, E props/FX (sparks, glints,
smoke, glow, lightning), F living environment, G parallax.
- Pace by quarter: steady ~5.3 s/shot feel for first 3/4 (composition
  still changes via camera), final quarter accelerates to ~1.8 s/shot
  for payoff. 57% of cuts land on a word start.
- Impacts in 3 tiers: puff + strokes; 1-frame starburst + object shake
  5 f; one white flash frame per video at climax only.
- Never repeat/loop/ping-pong frames to fake smoothness or length.
  Disclose any shortcut in a sample before the user finds it.

## 10. Captions (seen)
- **1-2 words at a time** (rarely 3), white bold rounded font (Lilita One
  style), black outline, centred at **y ~65-72%** of frame height,
  modest size (~4% of frame height), small pop 88->100% on entry.
- No black band, no yellow highlight, caption band clear of faces.
- Sync word-by-word to edited voice; spot-check sync at several times.

## 11. Audio
- Voice -14 LUFS / peak -2 dBTP (section 4). Music bed ~20 dB under
  voice, light playful (ukulele/pizzicato/light-jazz feel), never silent,
  mood shift at reveal. Licence-free or self-made only.
- SFX ~8 hits per 10 s, peaking ~12 dB under voice, frame-pinned to
  on-screen actions: whoosh on camera moves, chime on reveal, cartoon
  foley on gags (squeak, bloop, thud, ding, snap). About 1 in 3 scene
  changes gets a hit, not every one. Sparser in long videos.

## 11.5 Engine — three.js (mandatory)
Is skill ke saath **three.js** use hota hai. Set, camera, lighting, shadow,
parallax — sab three.js scene mein banta hai; character usi scene ke andar
2D canvas billboard hota hai. Koi flat image background ya slideshow nahi.
- **Stack**: three.js (base engine `~/workspace/ricks-style-sample/v3/`,
  three ^0.188.0, puppeteer-core headless Chrome frame render) + ffmpeg
  (captions burn-in, voice/music mux, loudness) + faster-whisper (word
  timestamps). Node render, sab Muse ki machine par, user ka data nahi.
- **Renderer**: `THREE.WebGLRenderer` antialias, `preserveDrawingBuffer`,
  `shadowMap` PCFSoft, `ACESFilmicToneMapping`, exposure ~1.0-1.12,
  `outputColorSpace = SRGBColorSpace`, 1080x1920.
- **Camera**: `THREE.PerspectiveCamera`, FOV animated per shot (wide
  ~85-100 in close flight, ~45-70 wides), position + lookAt target +
  roll (camera.up tilt / rotateZ after lookAt, ±2-4° drift) keyframed
  per line with bell easing; flight path planned in shot list.
- **Set**: three.js geometry (Box/Cylinder/Cone/Sphere/Plane) with
  painted `CanvasTexture`s (3-5 tones), ink-outline edges, fog for depth,
  foreground/mid/background layers at real z-depths for parallax.
- **Characters: reference look — drawn figure, black outline following
  body perspective (user corrected 2026-12-26: "reference mein jaisa look
  hai waisa hai, 3D nahi hai, but black outline body ke perspective ke
  according hai")**. NOT a true 3D mesh (toy look = wrong, v2 rejected
  for look change) and NOT flat colour either. Character is a drawn
  figure (canvas billboard in the three.js set) with: thick near-black
  outline that wraps the contour and changes with pose/perspective
  (heavier at bottom/side), cylindrical body shading (highlight centre,
  dark edges, bands curving like rings), round head shading (white
  centre, crescent side shade), side-profile poses redrawn when turning
  (reference 0:26, 0:32), long stick limbs with outline, detailed
  costume. Set/objects/grass/vehicles stay true three.js 3D; character
  drawing sits inside it with contact shadow and scene-matched light
  tint on clothes (face stays white). Look must match reference stills
  side-by-side; toy-like mesh look = fail.
- **Lighting**: `HemisphereLight` (warm sky / brown ground) +
  `DirectionalLight` warm key with shadow camera fitted to set +
  cool directional fill + `PointLight`s for fire/lamps/torches with
  flicker, halo sprites and warm pool decals. Shadows violet-brown via
  hemisphere/ambient tint, never grey.
- **FX**: three.js sprites/points for sparks, smoke, dust, fire glow;
  emissive materials for lamps, gold, lightning, explosion flash.
- **Render**: deterministic frame-by-frame (scene time = frame/30),
  parallel chunks, PNG/JPG frames -> ffmpeg H.264 + AAC, captions as
  ASS/overlay synced to word timestamps, loudness -14 LUFS / peak -2.
- Reuse set/cast builder functions across videos; new story = new cast
  drawings + new set dressing, same engine.

## 12. Pipeline (in order, no skipping)
1. Topic from user; research/fact-check sharpens angle, never replaces it.
2. Retention script per section 3 + shot list with camera plan per line.
3. Dialogue file to user; voice back; edit pauses/loudness; word times.
4. Cast sheet (new original cast) + set stills; user approves look.
5. **10 s sample** in full style; user verdict on look/motion/sync as
   separate points. Fix only the rejected part, keep approved parts.
6. Full render in parallel chunks, native 1080x1920, 30 fps. Engine:
   three.js set + canvas billboard characters (base:
   `~/workspace/ricks-style-sample/v3/`), captions burned in, music/SFX.
7. Self-QA before delivery (section 13). Fix failing shots, re-render.
8. Deliver light file + specs + honest gaps; ask verdict. No upload
   without explicit approval of that exact video.

## 13. QA gates (all must pass before sending)
- **Reference comparison**: our stills placed side-by-side with reference
  contact sheets (section 0) at same size — character proportions,
  lighting pools, camera roll/framing, caption size/position checked
  trait by trait against the timestamp guide. Any missing trait = fix.
- Contact sheet every 0.25 s eyeballed against this skill; still from
  middle of EVERY shot checked (no hat-only/empty frames).
- Character: head/body/leg proportions, detailed costume, white unlit
  face, brows visible, palette locked, no size/position drift, no boil.
  **Reference-look check**: drawn character, black outline following
  body perspective, cylindrical shading, round head — true-3D toy mesh
  look = fail, flat colour = fail. Set/objects true three.js 3D.
  **Cylindrical body check**: torso shading wraps around a rounded
  cylinder, bands/hem curve like rings; flat board body = fail.
  Hat fully inside canvas (top padding), cap not cut in any still.
- Camera: moving ~92% of time, composition change <=2.2 s, bell easing,
  no parking, no shake, landings on stressed words.
- Motion: every 0.5 s window has new motion; action matches narration
  line by line; character still in pauses; zero repeated frames
  (duplicate-frame check run, result stated).
- Set/light: foreground+mid+background, alive motions listed and
  visible, warm pool vs cool fill, shadows not grey, face contrast high.
  **Detailed-object check**: no plain colour-filled shape standing bare —
  every background object has construction detail, texture, shading and
  contact shadow (three.js geometry + CanvasTexture, section 6/11.5).
  **Floating check**: koi cheez hawa mein nahi — prop haath mein,
  zameen/table par, support se latki, ya haath se phenki gayi arc mein.
  **Grass/ground check**: foreground tufts, textured dirt, path/stones;
  flat plane = fail. Sab kuch reference jaisa, element by element.
- Captions: 1-2 words, white, y~68%, sync spot-checked.
- Audio: pauses <=0.45 s, -14 LUFS, peak -2, music under voice, SFX pinned.
- File plays on phone: light copy sent first, size/specs stated.

## 14. Known failure modes (our rejected samples — do not repeat)
Body too big/boxy with short legs; plain costume; flat/empty background;
no foreground layer; static or cut-based camera; flat lighting; face
tinted by scene; captions too big or yellow; no crowd reactors; no prop
FX; slow expression changes; script pace slow with long pauses; promising
reference quality from an unproven route. State each route's real ceiling
before building; honest "ye route itna hi dega" beats another fast attempt.

## 15. Extra mechanisms (reference 2: "The Instinct That Makes You Crash")
Reference: https://youtube.com/shorts/aD73kaL_PtY (Ricks Clips, 59.5s,
15.4M views at fetch 2026-12-26). Measured: 218 words, 220 wpm, pauses
max 0.38s, -14.0 LUFS, 22 shots / 21 cuts but opening is ONE 9.5s flight
with zero cuts in first 5s. Mechanisms below were NOT in sections 0-14;
add them to the toolbox, use when story fits. Original story/characters
only, reference frames stay private.
- **Time-lapse transformation**: seed -> full tree in ~1s (0:00-0:01),
  growth scale + dust burst + character knocked back. Same for building,
  repair (wrecked car -> fixed 0:36), ageing, seasons.
- **Counter/scoreboard gag**: in-world sign with number that changes on
  the event ("days since..." 7 -> 0 at crash, 0:09-0:11). Number flip
  lands on impact word; sign is a physical prop on posts.
- **Assembly build**: workers on ladders build a giant sign piece by
  piece in shot (frame -> bulbs -> flashing arrow 0:12-0:15); finished
  sign then changes the story (crashes double). Flashing bulb chase
  animation, day -> night same set to show it glowing.
- **Vehicle system**: detailed 3D vehicles (car, tow truck, cruiser)
  with wheels turning, suspension bounce, headlights + light pools,
  brake lights, driver visible inside, signs/livery text on body.
  Driving shots: chase cam behind, side tracking, aerial follow,
  interior dashboard POV (steering wheel, gauges, windshield, wipers).
- **Crash physics gag**: vehicle veers, hits, flips/rolls, dust burst,
  tire detaches and rolls away, smoke column; character climbs out
  furious. Impact on stressed word, debris settles, nothing floats.
- **First-person mechanism POV**: reveal shown from inside the subject's
  eyes (driver POV 0:43-0:58): target sign grows in windshield, eyes
  lock (face close-up, pupils fix), hands slowly turn wheel toward it
  while narration explains. Mechanism = what the character sees/does,
  not only cutaway prop.
- **Label sign reveal**: mechanism name appears as physical road sign
  in world ("TARGET FIXATION" 0:43) that camera pushes into; text is
  diegetic, not overlay. Use for named trick/fact.
- **Day-night-weather cycle in one set**: same location day -> dusk ->
  night headlights -> rain (wet road reflections, wipers 0:49-0:58) ->
  dawn. Light/weather tells time and mood; rain streaks + reflections.
- **Callback payoff**: final gag reuses earlier prop smaller/changed
  (tree -> stump crash 0:40, flashing sign still on stump 0:58).
  Setup prop returns transformed; last 1-2s, no CTA.
- **Business/money visual**: character profits from the problem (tow
  guy lawn chair + cash, 0:17-0:22); watcher reaction when business
  falls (chair tip-over 0:35). Secondary character with own arc.
- **Authority escalation**: expert/authority tries to prove it wrong
  and fails worse (sheriff 15 mph, both hands, still crashes 0:24-0:28;
  speed sign prop shows the number). Escalation by character status.
- **Aerial scale flight**: camera rises to map-like aerial of road/fields
  showing emptiness/scale, character shrinks to dot, then dives back
  (0:05-0:09, 0:38-0:40). One continuous move, no cut.
- **Interior sets**: garage/workshop with tools, lift, shelves (0:36);
  car interior. Interior-exterior transitions through door/windshield.

## 16. Perspective mechanisms — saare angle (both references analyzed)
User, 2026-12-26: "saare perspective mechanism analyze karke daal".
Sources: Ref1 Flying Thunder + Ref2 Instinct Crash, contact sheets
frame-by-frame. Section 5 = character views, Section 8 = camera moves;
this section = WHICH perspective, WHEN, and facing/gaze per angle.
Original story/characters only; timestamps are technique references.

### 16.1 Shot-planning rule (mandatory)
Har shot mein pehle ye 5 cheezein likho, phir render:
1. **Camera position**: front / 3-4 L / 3-4 R / side L / side R / back /
   over-shoulder / POV / aerial / low / high / macro / interior.
2. **Camera height + distance**: eye / waist / ground / top; figure %
   of frame height.
3. **Character facing**: kiski/kis cheez ki taraf munh (action target),
   kabhi camera ki taraf nahi jab tak dialogue camera se na ho.
4. **Gaze**: nazar kis par (ball, prop, dusra character, door ki cheez);
   eyes leading edge par jab side/back view ho.
5. **Move + landing word**: flight path aur kis shabd par composition
   land karegi (Section 8).
Ek hi angle do shot lagatar nahi; scale macro -> wide -> face ghoomta rahe.

### 16.2 Perspective catalog
| # | Perspective | Camera kahan | Facing/gaze | Kab use | Ref timestamps |
|---|---|---|---|---|---|
| 1 | Front eye-level | character ke saamne, aankh unchai | munh camera-side lekin nazar prop/saathi par, expression full | dialogue, reaction, hook pehchan | R1 0:00, 0:28; R2 0:29 |
| 2 | 3/4 left / 3/4 right | saamne-side 30-45° | chehra leading edge ki taraf sikuda, dono aankhein dikhti | default story angle, baat-cheet | R1 0:09-0:15, 0:36; R2 0:17 |
| 3 | Side L / side R (profile cheat) | bilkul side se | nazar aage disha mein, body patli cylinder, stride | chalna, daudna, batting stance, action disha | R1 0:26, 0:32; R2 0:24 |
| 4 | Back / 3/4 back | peeche ya peeche-side | peeth dikhti, nazar target par (dikhta nahi, sir jhuka/utha se padhta) | bat marna, phenkna, dekhna, follow-through | R1 0:12 bow, 0:58; R2 0:45 |
| 5 | Over-shoulder | ek character ke kandhe peeche se dusre par | aage wala back/3-4, dusra front reaction | dialogue takraar, dhamki, samjhana | R1 0:12-0:14; R2 0:52 |
| 6 | First-person POV | character ki aankhein | jo wo dekhta wahi frame; haath neeche se aate | mechanism reveal, darr, nishana jamna | R2 0:43-0:58 |
| 7 | Dashboard / vehicle POV | gaadi ke andar, steering+gauge+windshield | sadak/target centre mein badhta | driving, crash tak ka safar | R2 0:49-0:58 |
| 8 | Aerial / top-down scale | bahut upar se, map jaisa | character bindu, jagah ki vishaalta | khaali jagah, bheed, safar, stakes number | R1 0:04-0:06; R2 0:05-0:09, 0:38 |
| 9 | High angle | upar se neeche | character chhota, paristhiti badi | phasna, haar, bheed gherna | R1 0:20, 0:54; R2 0:46 |
| 10 | Low angle | zameen se upar | character bada/taakatwar, aasmaan peeche | taakat, dhamki, bada aadmi, payoff | R1 0:54-0:57; R2 0:13 |
| 11 | Ground-level macro prop | prop ke barabar, prop frame bharta | character peeche chhota/blur, nazar prop par | hook prop, mechanism cutaway, khatra | R1 0:00-0:02, 0:44-0:52 |
| 12 | Wide scale reveal | door se poora set | character chhota, mahaul kahani | jagah badalna, samay badalna, payoff | R1 0:58; R2 0:58 |
| 13 | Foreground-occluder frame | ghaas/deewar/darwaza aage, character beech se | chhup kar dekhna, nazar target par | chori-chhupe, jhaankna, gehrai | R1 0:18, 0:24; R2 0:00 |
| 14 | Interior two-shot | kamre/tent/garage ke andar, deewarein frame | aamne-saamne 3/4, nazar ek dusre par | dialogue, yojana, repair | R1 0:09-0:17; R2 0:36 |
| 15 | Chase-behind | chalte character/gaadi ke peeche | peeth dikhti, disha aage | daud, gaadi chalana, peecha | R2 0:22-0:24, 0:45 |
| 16 | Side-tracking | side se saath-saath chalta camera | side view, background behta | daud, gaadi, walk cycle dikhana | R2 0:24-0:27; R1 0:19 |
| 17 | Orbit/arc around | character ke chaaron or ghoomta | facing wahi, view front->side->back badalta | reveal, takraar, khoobsurat pal | R1 0:36-0:38; R2 0:31-0:35 |
| 18 | Push-in to face | door se chehre tak | expression badhta, nazar target par jami | reaction, samajh aana, darr | R1 0:28, 0:48; R2 0:51-0:54 |
| 19 | Pull-back reveal | paas se door, bada sach khulta | character chhota hota, aas-paas ka khatra dikhta | twist, bheed, nuksaan ka size | R1 0:02-0:06; R2 0:32-0:35 |
| 20 | Snap zoom accent | ek jhatke mein paas | impact par expression/prop | takkar, chillana, punchline | R1 0:43; R2 0:27 |
| 21 | Through-door/windshield | darwaze/sheeshe ke paar se | frame ke andar frame, bahar ki duniya | andar->bahar, gaadi se bahar dekhna | R1 0:17-0:19; R2 0:25, 0:52 |
| 22 | Cutaway / exploded prop | prop hawa mein khula hua, hisse alag | character gayab ya side mein chhota | mechanism samjhana (andar kya hai) | R1 0:44-0:53 |
| 23 | Crowd ring | bheed ke beech se, siron ke upar se | sabki nazar centre wale par | shart, tamasha, gherna | R1 0:36-0:38 |
| 24 | Reaction insert | side character ka chehra paas se | nazar action ki taraf (frame ke bahar) | comedy reaction, darr, lalach | R1 0:23, 0:35; R2 0:35 |
| 25 | Sky/ceiling tilt-up | neeche se aasmaan ki or | character neeche chhota, upar bada sach | dhamaka, ped girna, roshni | R1 0:57; R2 0:32 |
| 26 | Mirror/window reflection | sheeshe mein chehra | asli peeth, reflection mein expression | gaadi, kamra, chhupा reaction | R2 0:52 |
| 27 | Sign/board push | board ki or badhta camera | board ka shabd/number kahani | naam reveal, counter gag, speed | R2 0:09, 0:24, 0:43 |
| 28 | Time-lapse fixed frame | camera sthir, samay tez | cheez badalti, character hairan side mein | ugna, banna, marammat, din-raat | R2 0:00, 0:15, 0:36 |

### 16.3 Facing/gaze rules per angle
- **Action angle = peeche/side**: bat, talwaar, phenkna, daudna — camera
  peeche-side, peeth/3-4 back, nazar target par. Camera ki taraf munh
  karke action = galat (user: "back dikhegi na ki camera ki taraf dekhega").
- **Dialogue angle = 3/4 aamne-saamne**: bolne wala sunne wale ki taraf,
  sunne wala bolne wale ki taraf; over-shoulder mein peeche wale ki peeth.
- **Reaction angle = front/3-4 paas**: expression padhna hai to chehra,
  lekin nazar action ki disha mein, camera mein nahi.
- **Reveal angle = POV ya macro**: mechanism ya to character ki aankh se,
  ya prop ke andar se; narrator ka shabd landing par.
- **Payoff angle = wide/low**: sabse bada frame, character chhota ya
  neeche se bada, asar poora dikhe; aakhri 1-2s, koi CTA nahi.
- **Gaze hamesha kisi cheez par**: ball, prop, saathi, door ka nishana.
  Khaali camera mein ghoorna sirf tab jab character camera se baat kare.
- **Sir ka jhukaav gaze batata hai** jab chehra na dikhe: ball neeche to
  sir neeche, aasmaan ki cheez to sir upar, peeth wale shot mein bhi.

### 16.4 Perspective badalne ke tareeke (transitions)
- **Continuous flight (default)**: ek hi udaan mein front -> side -> back
  ya macro -> wide -> face; composition har ~2s badle, cut nahi (Sec. 8).
- **Foreground wipe**: ghaas/khambha/darwaza frame se guzre, usi pal angle
  badal jaye (R1 0:18 gate, R2 0:12 ped).
- **Prop follow**: camera prop ke saath chale (ball, gaadi), prop rukte hi
  naya angle wahi se shuru (R1 0:00-0:02, R2 0:27 crash).
- **Hard cut sirf**: jagah badalna, samay badalna, payoff — shabd ki
  shuruaat par (R2 mein 21 cut, lekin shuruaat 9.5s bina cut).
- **Scale jump**: macro prop -> seedha wide (ya ulta) ek hi move mein;
  do medium shot lagatar kabhi nahi.
- **180-degree dhyaan**: dialogue/action ki disha ulta na ho jaye; batsman
  jis taraf ball dekhe, bowler usi disha mein rahe har angle mein.

### 16.5 Angle chunne ka formula (kahani ke hisaab se)
Hook = macro prop ya front pehchan (0-3s) -> Stakes = aerial/wide ->
Takraar = over-shoulder/3-4 -> Action = side/back tracking ->
Reaction = front insert -> Escalation = crowd ring/low angle ->
Sawaal = push-in face -> Reveal = POV/cutaway/sign -> Payoff = wide/low
+ callback angle (pehle wala angle, badli hui cheez ke saath).

## 17. Action mechanics — sharir kaise chalta hai (both references analyzed)
User, 2026-12-26: "agar ball samne se aa rahi hai to kis taraf dekh ke
marega, marte samay peeche se uska kapda back side wala part dikhega,
ye sab reference analyze karke add karo, baar baar bolna pad raha hai,
pair kaise mudte hai, koi girta kaise hai, ye sab doosri reference me
hai na, to dekho dono ko aur add karo."
Sources: R1 = Flying Thunder, R2 = Instinct Crash, contact sheets
0.25s frame-by-frame + action frames. Sec.5 = look/views, Sec.8 =
camera, Sec.16 = perspective choice; this section = BODY in action.
Original story/characters only; timestamps = technique reference.

### 17.1 General rules (har action par lagu, bina bole)
1. **Nazar hamesha action par**: ball aa rahi hai to nazar ball par,
   talwaar mar raha hai to nazar nishane par, gaadi chala raha hai to
   sadak par. Sir aur aankhein target ko follow karte hain; camera ki
   taraf dekhna sirf dialogue-to-camera mein.
2. **Camera peeche/side se = kapda back side wala part dikhega**: jab
   character samne ki cheez par action kare (bat, talwaar, phenkna,
   dhakka), camera uske peeche-side rehta hai, isliye kapdon ka BACK
   hissa dikhta hai — peeche ke band, sash ki aadi patti, collar ka
   peeche wala kinara, topi/baal ka peeche wala hissa, chehra nahi ya
   sirf leading edge par aadha. Front kapda (emblem, V collar) tabhi
   dikhe jab character sach mein camera-side ghume.
3. **Pair kabhi seedhe khambhe nahi jab harkat ho**: ghutne mudte hain,
   ek pair aage ek peeche (stride), wazan ek pair se dusre par jaata
   hai, edi/panja zameen chhoota hai. Khade hone par bhi pair thode
   khule, wazan barabar ya ek taraf jhuka.
4. **Har action ke 4 phase**: (a) Anticipation/taiyaari 4-6 frame —
   shareer ulta jhukta/ghoomta hai, ghutne mudte hain, saans/expression
   badalta hai; (b) Action ~6 frame tez, ease-out, sabse bada pose
   impact shabd par; (c) Follow-through — shareer aage nikalta hai,
   kapda/baal/topi peeche reh jaate hain, overshoot; (d) Settle 8-10
   frame — wazan sambhalta hai, chhota bounce, expression naya.
   Bina anticipation seedha action = kata hua lagega.
5. **Weight shift dikhna chahiye**: jhukne par kamar peeche, marne par
   wazan aage wale pair par, uthane par pair chaade aur ghutne mude.
   Shareer ka centre hamesha pairon ke beech ya girne ki disha mein.
6. **Kapda shareer ke saath**: band/hem ghumav ke saath sikudte-phailte
   hain (Sec.5 foreshortening), sash disha consistent, tez harkat mein
   hem/sleeve ek frame peeche (lag), rukne par settle swing.
7. **Prop contact**: haath prop ko pakde hue dikhe (ungliyaan nahi,
   ball-hand prop ke upar/neeche chipka), prop ka wazan shareer jhukaye,
   chhodne par hi prop alag ho (Sec.5 no-floating).
8. **Zameen contact**: khade pair ke neeche contact shadow, chalte mein
   shadow pair ke saath, kudne/girne mein shadow chhota-bada hota hai,
   girne par dust/impact ring.
9. **Expression action se pehle badalta hai**: aankhein 1 frame pehle
   khulti/jamti hain, munh impact par khulta hai, saathi 6-9 frame baad
   react karte hain (Sec.5 acting).
10. **Disha kabhi ulta nahi**: ball jis taraf se aayi, batsman usi taraf
    dekhega har angle mein (180-degree, Sec.16.4); camera badle to bhi
    facing wahi.

### 17.2 Action catalog (dono reference se)
| Action | Facing/gaze + camera | Shareer / pair / baanh | Kapda kab kaisa dikhta | Phase timing | Ref |
|---|---|---|---|---|---|
| Bat se ball marna (batting) | Ball samne se, nazar ball par sir jhuka hua; camera peeche-side (3/4 back) | Side-on jhuka stance, ghutne mude, bat neeche tap, backlift mein shareer peeche ghoomta, swing mein kamar ghoomti, wazan aage pair par, follow-through mein peeche wala pair edi uthata | Marte samay **back side wala kapda** dikhta hai: peeche ke band, sash, collar peeche; ghumne par side sikuda band; emblem sirf ghumne ke aakhir mein jhalakta | Tap-tap idle, backlift 4-6f, swing 4-6f impact shabd par, follow-through 6-8f, settle | R1 0:32-0:34 talwaar swing isi pattern par; Sec.5 cricket |
| Talwaar/axe chalana (chop/whack) | Nazar nishane par neeche, camera side/peeche-side | Dono haath handle par, baahen upar peeche, shareer peeche jhuka, phir aage jhuk kar kaatna, ghutne mudte, pair stride | Side/back band sikude, hem aage jhukne par latakta | Uthana 6f, kaatna 4f chingari ke saath, rukna, hairani | R1 0:32-0:33; R2 0:30-0:32 axe |
| Phenkna / bowling / roll karna | Nazar nishane par, camera side ya peeche | Run-up/ek kadam, phenkne wala haath peeche-upar ghoomta, dusra haath balance, shareer twist, release sabse unche point se, follow-through mein shareer aage jhukta, peeche pair uthta | Twist mein side kapda sikuda, back jhalakta; release par sash ghumta | Wind-up 6f, release 2f, arc gravity, follow 6f | R1 0:00 roll, 0:11 toss, 0:19 roll; Sec.5 bowling |
| Pakadna (catch) | Nazar aati cheez par upar, camera 3/4 front/side | Dono haath aage-upar khule, ghutne halke mude, pakadte hi haath seene ki taraf kheenchta (wazan sambhalna), chhota peeche kadam | Front kapda dikhta (pakadne wala camera-side ghuma ho to), band phailte | Haath khulna pehle, pakad impact, kheenchna settle | R1 0:12 catch-back |
| Daudna (run) | Nazar aage disha mein, camera side-tracking ya peeche chase | Shareer aage jhuka, ghutne unche uthte-mudte, ek pair zameen par dusra hawa mein muda, baahen ulta swing (daaya pair aage to baayi baanh aage), sir sthir, bob har kadam | Side kapda sikuda, hem peeche udta, sash peeche | Cycle ~0.4-0.5s, pair zameen chhoote hi dust halka | R2 0:24 saathi daud; R1 0:18-0:19 sneak-run |
| Chalna / creep (chhup ke) | Nazar target par, camera side/front 3/4 | Jhuka shareer, ghutne mude, chhote kadam, panje par wazan, baahen shareer se chipki ya balance, sir aage | Side/back kapda, band sikude | Dheere cycle 0.53s (Sec.5), ruk-ruk ke dekhna | R1 0:26 creep, 0:17-0:19 sneak; R2 0:24 walk |
| Kudna / dive | Nazar landing par, camera side/wide | Ghutne mod kar baithna (anticipation), baahen peeche, phir upar-aage uchhal, hawa mein pair mude/peeche, landing ghutne mod kar, baahen balance | Hawa mein hem upar, side/back dikhta disha ke hisaab se | Baithna 4f, hawa 8-12f gravity, landing squash 4f | R1 0:23 dive for cover; R2 0:01 knocked jump |
| Girna (fall) | Nazar girne ki disha/zameen, camera side/wide taaki poora shareer dikhe | Pehle santulan bigadta (baahen ghumti, ek pair fisalta), shareer gravity se jhukta-ghoomta, haath zameen ki taraf bachaav mein, ghutne mudte, zameen par shareer roll/slide, pair upar ki taraf uchhalte, dust burst, phir uthaav: haath tek kar, ghutna mod kar khada | Girte samay back/side kapda, hem ulta, topi fisalti; zameen par kapda sikuda | Fisalna 4f, girna 6-8f tez hota hua, impact dust, pada rehna 8f, uthna 10f | R2 0:01 ped se dhakka girna, 0:35 chair tip fall; R1 0:17 falls asleep jhukna |
| Baithna / kursi par / tip-over | Nazar saamne ki cheez par, camera 3/4 | Ghutne mod kar peeche baithna, pair zameen par khule, peeth kursi se, baahen ghutno/armrest par; tip-over mein kursi peeche ghoomti, pair uthte, baahen pakadne ko ghumti | Front/side kapda, baithne par band sikude kamar par | Baithna 6f, settle bounce; tip 8f | R2 0:19-0:22 lawn chair, 0:35 tip; R1 0:02 baith kar khana |
| Jhukna / bow / pranam | Nazar neeche/saamne wale ke pair, camera side/back | Kamar se jhukna, sir neeche, baahen peeche ya jodi hui, pair seedhe saath, phir dheere uthna | **Back kapda poora dikhta hai**, sash aadi, topi/baal peeche | Jhukna 8f, rukna, uthna 8f | R1 0:12 bow |
| Seedhi chadhna (ladder) | Nazar upar kaam par, camera side/wide | Ek haath seedhi, dusra kaam, pair alag-alag dande par ghutne mude, shareer seedhi se chipka, upar dekhna | Side/back kapda, band sikude | Kadam-dar-kadam, kaam par rukna | R2 0:12-0:15 ladder sign |
| Keel thokna / banana (build) | Nazar keel/kaam par, camera side/3/4 | Ek haath cheez pakde, dusra hathoda peeche-upar, shareer halka peeche, thokte hi aage jhukna, pair stride balance | Side kapda, sleeve baanh ke saath | Uthana 4f, thokna 2f, dohraana | R2 0:12-0:13 nailing |
| Gaadi chalana (drive) | Nazar sadak/target par, camera dashboard POV ya side window | Dono haath steering par, shareer seat se chipka, mod par shareer halka ulta jhukta, sir target ki taraf ghoomta, aankhein jamti (fixation) | Front/side kapda seat par sikuda; POV mein sirf haath | Steering dheere ghoomta nazar ke peeche-peeche | R2 0:25-0:27, 0:49-0:58 POV |
| Crash / takkar jhatka | Nazar takkar wali cheez par, camera wide/side | Gaadi palatti/roll, shareer seat mein aage jhatka, haath steering par jamme, phir darwaza khol kar bahar nikalna: pair pehle, shareer jhuka, khada hokar gussa pose (mutthi, pair chaade) | Side/back kapda nikalte samay | Takkar impact shabd, roll 8f, dust, nikalna 10f | R2 0:10, 0:27, 0:40 crash; 0:28-0:30 climb out |
| Ped lagana / khodna (plant/dig) | Nazar gaddhe par neeche, camera 3/4 side | Jhuka shareer, ghutne mude, haath zameen par, mitti hatana, phir peeche hatna hairani mein | Side kapda, hem zameen ke paas | Khodna dohraana, ugna time-lapse, dhakka girna | R2 0:00-0:01 plant |
| Hilana / shake karna | Nazar haath wali cheez par, camera front 3/4 paas | Dono haath cheez par, baahen aage-peeche tez, shareer saath hilta, pair stride, expression badalta sunne ke liye kaan paas | Front kapda, band hilte | Shake 6-8f, ruk kar sunna | R1 0:27-0:29 shake |
| Uthana (lift heavy) | Nazar cheez par, camera side/low | Pair chaade ghutne mude baithna, dono haath neeche, shareer peeche jhuka wazan, uthte samay pair seedhe, baahen upar, chehra zor wala, chhota kaanpna | Side/back kapda, band kheenchta | Baithna 6f, uthana 8f dheere, pakde rehna | R1 0:56 hammer lift |
| Dhakka / kheenchna (push/pull) | Nazar cheez/disha par, camera side/peeche | Shareer disha mein jhuka, pair stride peeche wala dhakka deta ghutna muda, baahen seedhi cheez par, kadam chhote | Back/side kapda | Zor lagna, cheez hilna, kadam | R1 0:19 roll push; R2 0:18 truck park |
| Dekhna / react karna (watch) | Nazar action par, camera front insert ya over-shoulder | Shareer action ki taraf jhuka/lean, haath munh par ya ishara, pair jagah par, expression 1f swap, saathi staggered | Front/3-4 kapda | Reaction action ke 6-9f baad | R1 0:23, 0:35; R2 0:35 watch fall |
| Bheed uchhalna / cheering | Nazar centre action par, camera crowd ring | Sab alag timing par uchhalte, baahen upar, ghutne mod kar landing, munh khula chillana, kuch girte-haste | Front/side mile-jule, rang alag | Uchhal staggered, kabhi sab ek saath nahi | R1 0:36-0:38 betting crowd |
| Sona / neend jhukna | Aankhein band, sir jhukta, camera front/side | Shareer dheela, sir side jhukta, baahen latki, ghutne halke mude khade-khade jhoomna | Front kapda dheela | Jhukna dheere 12f, jhatke se jaagna | R1 0:16-0:17 falls asleep |
| Ishara / samjhana (point/present) | Nazar saathi/prop par, camera 3/4 | Ek baanh prop ki taraf seedhi, dusri peeche/kamar par, shareer prop ki taraf ghooma, sir prop phir saathi | Side/front kapda, sash disha | Ishara impact shabd par | R1 0:09-0:10 present; R2 0:13 sign |

### 17.3 Pair kaise mudte hain (leg mechanics detail)
- **Ghutna hamesha aage ki taraf mudta hai**, peeche kabhi nahi; edi
  uthne par panja zameen par rehta hai (toe-off), landing par pehle
  panja/edi phir poora pair.
- **Stride**: aage wala pair ghutna halka muda landing, peeche wala
  pair seedha hota dhakka dekar, phir hawa mein ghutna mod kar aage
  aata hai. Dono pair ek saath hawa mein sirf kudne/daudne ke pal bhar.
- **Wazan wala pair seedha-sa**, khaali pair muda hua; khade pose mein
  ek pair par wazan, dusra halka muda side mein (contrapposto) — dono
  pair khambhe jaise parallel = murda pose, fail.
- **Baithne par**: ghutne 90° mude, pair zameen par, jangh aadi.
  **Jhukne par**: ghutne halke mude, kamar peeche. **Girne par**: pair
  hawa mein mude-ghumte, landing par ghutne mod kar jhatka khaate.
- **Joota oval pair ke saath ghoomta hai**: aage kadam par panja disha
  mein, peeche pair par edi uthi hui oval tedha.

### 17.4 Girna detail (koi girta kaise hai)
1. Santulan bigadna: baahen ghumti (windmill), ek pair fisalta, shareer
   girne ki disha mein jhukta, expression hairani 1f.
2. Girna tez hota hua (gravity): shareer ghoomta, haath zameen ki taraf
   bachaav, pair peeche-upar, kapda/topi lag.
3. Impact: dust burst + chhota bounce/roll, shareer zameen par phaila
   ya side par, pair mude hue alag disha mein, shadow bada phaila.
4. Pada rehna: 8-12f sthir, sir uthakar dekhna, expression badalna.
5. Uthna: haath tek, ghutna mod kar aadha baithna, phir khada, kapda
   jhaadna — seedha khada ho jana kabhi nahi.
Chair tip, dhakka, fisalna, takkar — sab isi kram se (R2 0:01, 0:35).

### 17.5 Batting wala poora kram (user ka sawaal, pakka jawab)
Ball samne se (bowler ki taraf se) aayegi, to batsman **usi taraf
dekh ke marega**: side-on stance, sir ghuma hua bowler ki taraf, nazar
ball par ball ke saath-saath neeche aati hui. Camera batsman ke
**peeche-side** rahega, isliye marte samay uske kapde ka **back side
wala part** dikhega — peeche ke band, sash, collar peeche, topi ka
peeche hissa; chehra sirf leading edge par aadha jab sir ball ki taraf
ghuma ho. Backlift mein shareer peeche ghoomta hai (back aur zyada
dikhta), swing mein kamar ghoomti hai, bat ball se takrata hai impact
shabd par, follow-through mein shareer aage ghoom kar side/front ki
jhalak deta hai, peeche wala pair edi uthata hai, phir settle mein
wapas stance. Bowler ulta disha mein: run-up, haath ghoomta, release,
nazar batsman par. Dono ki disha har angle mein consistent.

### 17.6 Action QA checklist (har shot, render se pehle aur still par)
- [ ] Nazar action/target par hai, camera par nahi?
- [ ] Facing sahi disha mein hai (ball/talwaar/gaadi ki taraf)?
- [ ] Camera peeche/side hai to kapda back side wala dikh raha hai,
      front emblem galti se to nahi dikh raha?
- [ ] Pair mude hain, stride/wazan dikh raha hai, khambhe to nahi?
- [ ] Anticipation -> action -> follow-through -> settle, chaaron hain?
- [ ] Prop haath mein hai, chhodne par hi alag hua, hawa mein latka nahi?
- [ ] Girna hai to gravity, dust, pada rehna, uthna — kram poora hai?
- [ ] Contact shadow pair ke saath hai, kudne/girne par badla hai?
- [ ] Expression action se pehle/impact par badla, saathi baad mein?
- [ ] Kapda shareer ke ghumav ke saath sikuda/phaila, sash disha wahi?
Ek bhi nahi = pose theek karo, render mat bhejo. User ko baar-baar
bolna pade to skill fail hai — ye checklist hi jawab hai.
