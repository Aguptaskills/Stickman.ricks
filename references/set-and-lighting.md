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
