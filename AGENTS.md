# stickman.ricks — agent instructions (Codex / Antigravity / Muse / Claude)

Ye ek **video-making skill** hai. Is repo se Antigravity, Claude, Codex aur
Muse — chaaron ditto-style animated comedy explainer videos bana sakte hain.

## Pehle ye padho
1. `SKILL.md` — poori skill, yahi asal niyam hai. Koi video banane se pehle
   Section 0 (reference video + timestamp guide) zaroor padho.
2. `references/` — character, set+lighting, camera, script, captions,
   three.js engine ki alag files.
3. `templates/shot-list.md` + `templates/style.json` — har video ka plan
   aur machine-readable numbers.

## Pakke niyam (SKILL.md se, yahan sirf yaad-dihani)
- Reference: https://youtube.com/shorts/R-mWVMM-LAs — style ditto, lekin
  kahani, character, poshaak, jokes, awaaz hamesha original.
- Engine: **three.js 3D set** + drawn character (black outline body ke
  perspective ke according, cylindrical shading). True-3D toy mesh look
  nahi, flat colour bhi nahi — reference wala look.
- Character: bada gol safed chehra (3D shading), cylindrical shareer/kapde,
  lambe patle pair, topi poori canvas ke andar (kati topi = fail).
- Background objects detailed, grass reference jaisi, sab kuch waisa.
- Camera: ek continuous flight, roll drift, har ~2.1s naya composition.
- Captions: 1-2 shabd, safed, y~68%. Voice pause <=0.45s, -14 LUFS.
- Sample-first: 10 second sample approve, tab full video. Bina explicit
  approval ke kuch upload/publish nahi.
- Naya reference link aaye to `scripts/reverse_reference.py` se
  reverse-engineer karke numbers update karo.
- User se simple Roman Hinglish mein baat karo. Downloads/rendering agent
  ki machine par, user ka data nahi lagta — pehle bata do.

## Kaam ka flow
Topic -> script (beat formula) -> voice user se -> cast/set stills approve
-> 10s sample -> QA (reference side-by-side) -> full render 1080x1920 30fps
-> light file + honest gaps ke saath delivery.
