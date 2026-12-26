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

## 13. QA gates (all must pass before sending)
- **Reference comparison**: our stills placed side-by-side with reference
  contact sheets (section 0) at same size — character proportions,
  lighting pools, camera roll/framing, caption size/position checked
  trait by trait against the timestamp guide. Any missing trait = fix.
- Contact sheet every 0.25 s eyeballed against this skill; still from
  middle of EVERY shot checked (no hat-only/empty frames).
- Character: head/body/leg proportions, detailed costume, white unlit
  face, brows visible, palette locked, no size/position drift, no boil.
  **TRUE 3D check (sab kuch 3D)**: head/body are real three.js meshes
  (sphere head, cylinder body, geometry hat/limbs), lit by scene lights,
  parallax on camera flight — billboard/painted-only volume = fail.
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
