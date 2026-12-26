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
