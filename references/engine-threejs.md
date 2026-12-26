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
- **Characters**: drawn on 2D canvas each pose/expression ->
  `THREE.CanvasTexture` on a plane billboard that always faces camera
  (lookAt camera, y-locked), unlit material (`MeshBasicMaterial`) so the
  white face never tints; blob contact shadow mesh + real cast shadow.
  **3D look of face + clothes is painted into the canvas drawing**
  (reference 0:12 / 0:38 / 0:54): head sphere shading (white centre,
  lavender crescent side shade, bottom-heavy outline), costume volume
  (torso side gradient, raised bands with highlight+shadow edges, folds,
  buckle/emblem highlights, puffy sleeves, shaded hat dome + brim
  shadow). Where a part must turn in space (hat, emblem, prop), use real
  three.js geometry (sphere/cone/torus) with the same palette. Flat
  single-colour face or clothes in a still = QA fail.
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
