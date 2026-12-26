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
