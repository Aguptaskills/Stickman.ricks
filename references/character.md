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
- **Crowd**: extras matter — 3+ characters on screen often, reactors
  lean/laugh/fall in background. A lone character in empty set = fail.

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
