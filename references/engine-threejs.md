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
- **Characters are TRUE 3D meshes — sab kuch 3D (user, 2026-12-26:
  "abhi bhi body aur head 3d nahi hua, maine kaha ki sab 3d rakho")**.
  Painted-shading billboards are NOT accepted. Build in three.js:
  head = sphere (slightly wider than tall, white material, face features
  as small geometry/texture on the sphere front: brows, eyes, mouth
  swap by expression), hat = dome/cone geometry + brim disc,
  body = cylinder/lathe trapezoid with costume texture + raised band
  rings, belt + buckle, emblem disc, sleeves = tapered cylinders,
  arms/legs = thin cylinders with sphere joints, hands = spheres,
  shoes = flattened spheres. Lit by scene lights like the set (face
  stays near-white via material/emissive balance), real cast + contact
  shadows. Character turns/moves in 3D space; camera flight shows real
  parallax on head/body. Flat billboard character or painted-only
  volume = QA fail.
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
