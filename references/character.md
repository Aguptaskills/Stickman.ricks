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
