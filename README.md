# stickman.ricks

Ek agent skill jo reference Short jaisi **ditto style** animated comedy
explainer videos banati hai: code-drawn stick characters ek asli 3D set ke
andar, ek continuous camera flight (roll drift ke saath), garam-vs-thandi
lighting, 1-2 shabd ke safed captions, aur measured script formula.

Skill reverse-engineering se bani hai: reference video ko
[kelano86/reverse-video](https://github.com/kelano86/reverse-video) repo se
measure kiya gaya (cuts, camera, pacing, palette, loudness) aur frames ko
0.25s contact sheets par padha gaya. Saare numbers `SKILL.md` mein hain.

**Reference video:** https://youtube.com/shorts/R-mWVMM-LAs
("Why Samurai Feared The Flying Thunder" — Ricks Clips)
Style traits match hote hain; kahani, character, poshaak, jokes aur awaaz
hamesha apni original hoti hai. Reference ke frames/transcript is repo mein
nahi hain aur kabhi publish nahi hote.

## Install — Antigravity, Claude, Codex, Muse chaaron chalenge
Ye ek hi video-making skill hai; har tool apni entry file se `SKILL.md`
tak pahunchta hai (`AGENTS.md` Codex/Antigravity/Muse, `CLAUDE.md`
Claude, `GEMINI.md` Antigravity/Gemini, `SKILL.md` sab ke liye asal skill).

```bash
# Muse
cp -r stickman.ricks ~/workspace/custom-skills/
# Claude Code
cp -r stickman.ricks ~/.claude/skills/stickman-ricks
# Codex
cp -r stickman.ricks ~/.codex/skills/stickman-ricks
# Antigravity (workspace ke andar)
cp -r stickman.ricks <workspace>/.agent/skills/stickman-ricks
```
Ya bina install kiye repo kholo aur bolo: "SKILL.md padh kar ditto style
mein clip banao" ya reference link dekar "isko reverse engineer karke
aisi video banao".

## Kaise use karein / How to use
Ready copy-paste prompts [`PROMPT.md`](PROMPT.md) mein hain — ek line
wala, poora prompt, character look wala, clip aur long video wale,
Hinglish + English dono. Sirf topic badlo, baaki skill sambhalti hai.

## Repo structure
```
SKILL.md                        poori skill (agent yahi padhta hai)
references/
  reference-video.md            reference link + timestamp guide
                                (character / lighting / camera rolling)
  script-and-voice.md           beat formula + voice numbers
  character.md                  proportion, face, costume, acting
  set-and-lighting.md           3D set, alive background, palette, grade
  camera-and-editing.md         continuous flight, roll, moves, layers
  captions-audio-qa.md          captions, music/SFX, QA gates
  engine-threejs.md             three.js engine: renderer, camera,
                                lights, billboard characters, render
templates/
  shot-list.md                  per-line shot + camera plan template
  style.json                    machine-readable style numbers
scripts/
  reverse_reference.py          naye reference ko reverse-engineer karne
                                ka wrapper (reverse-video repo use karta hai)
examples/
  reference-teardown.md         measured teardown ka example
```

## Kaise kaam karta hai
1. Reference check (Section 0) — timestamps par character/lighting/camera
2. Script beat formula par, voice user deta hai, pauses <=0.45s, -14 LUFS
3. Cast sheet + set stills approve, phir **10 second sample** approve
4. Full render three.js 3D set + billboard characters, 1080x1920, 30fps
5. QA: reference ke saath side-by-side, contact sheet, duplicate-frame check
6. Kuch upload nahi hota bina explicit approval ke

## License
MIT — dekho `LICENSE`. Reference video apne creator ki hai; ye repo sirf
style ke measured traits sikhati hai, unka content nahi deti.
