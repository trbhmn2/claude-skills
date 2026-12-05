---
name: "cine-director"
description: "Direct cinematic AI videos: pick shot sizes, lenses, angles, lighting and camera moves, then write Higgsfield-ready multi-cut prompts (dialogue, suspense, reveals)."
---

# /cine-director

Turns a scene idea into a **directed shot list** and **copy-ready Higgsfield prompts**. Every shot gets a deliberate choice of size, lens, angle, light and movement, chosen for what the moment has to make the viewer feel. Sources: fal-ai-community `cinematography` skill (lens, light and colour vocabulary) and OSideMedia `higgsfield-shotlist-director` / `higgsfield-camera` (MIT; prompt law, one-move rule, tempo and monotony checks), plus classic suspense craft (Hitchcock's "bomb under the table", withholding, frame-within-frame).

---

## 1. Workflow

1. **Beat the scene.** Write the story as beats: setup, tension, turn, reveal. For each one, name the single feeling it must produce (dread, smugness, curiosity, payoff).
2. **Budget the runtime.** At roughly 4–6s per cut: ≤15s ≈ 3 cuts, ~20s ≈ 4–5, ~30s ≈ 6. Reserve **one hero hold (6–8s)** for the money moment. Cut lengths must add up exactly to the runtime.
3. **Choose each shot** from the tables in section 2, justifying every choice by the feeling. No choice is neutral.
4. **Run the monotony audit.** Read only the framing and movement column top to bottom. No three consecutive cuts may share both the same shot size and the same move.
5. **Split into generation envelopes.** Keep one prompt while the cast, location and emotional unit stay the same and it fits in 15s or less. Split when a character enters or exits, the location changes, there's an insert or cutaway, a reaction arc deserves its own time, or the prompt would carry more than 2 strong actions or more than 2 camera moves.
6. **Write the prompts** in the order from section 4. Present the shot list as a table first, then the prompts.
7. **Generate** (section 5). Preflight the cost, show the results, and ask the user to check faces, lip-sync and any stray text.
8. **Finish:** stitch the clips, add titles and end cards **in code (HTML/ffmpeg), never via the AI model**, and do a sound pass.

---

## 2. The vocabulary

### Shot size: what it does
| Size | Use for |
|---|---|
| Extreme wide | Isolation, scale, the empty room before something happens |
| Wide / full | Geography and blocking; plants where things are (the door!) |
| Medium | Body language, two-handers |
| Medium close-up (chest up) | Default dialogue |
| Close-up | Emotion, a line that matters |
| Extreme close-up | Eyes, sweat, a hand: peak tension, the "turn" |
| Insert | A prop or detail that carries plot |

### Lens feel (state it as "__mm lens feel")
| Lens | Effect |
|---|---|
| 14–20mm | Distortion, unease, kinetic interiors, looming figures at low angle |
| 24–28mm | Environment readable, documentary realism, establishing |
| 35mm | Natural cinematic eye; walking, doorways, honest two-shots |
| 50mm | Neutral, classic dialogue |
| 85mm | Compressed, isolating portraits; shallow background = secrets behind |
| 100mm macro | Eyes, textures, extreme details |
| 135mm+ telephoto | Surveillance, voyeurism, stacked depth, slow-motion walks |

### Angle
Eye level = honest. **Low** = power, threat, legend (use for the hero reveal). **High** = small, vulnerable, nervous. Dutch = unease (sparingly). OTS = relationship, conversation. POV = put the viewer in the character's head. Profile = graphic, cold, mysterious.

### Camera movement (**one primary move per shot**; mixing moves is the #1 cause of jitter and failed generations)
Locked-off (control, dread, deadpan) · slow push-in (realisation, pressure) · pull-back (isolation, reveal context) · dolly/truck left-right (spatial discovery, wipe-reveals past foreground objects) · tracking (follow action) · handheld (panic, intimacy) · orbit (inspection, swagger) · crane (scale, release). **Rack focus** shifts attention without moving the camera, which is ideal for "look behind them".

### Lighting
Low key (suspense, selective highlights) · hard key (graphic, dramatic) · top light (institutional, harsh: locker rooms, interrogations) · **backlight / silhouette** (mystery, legend, withholding a face) · rim light (separates the figure from darkness) · practicals (fluorescent tubes, exit signs, a flickering bulb) · motivated light (always give the light a source) · haze or atmosphere (makes beams visible and gives depth).

### Colour and texture
Cool cyan shadows = thriller. Sodium or amber = gritty tension. Desaturated = realism. One accent colour in an otherwise muted frame = where to look (e.g. a purple corridor glow). Fine film grain = organic. Halation = glowing highlights. Shallow depth of field = isolation. Deep focus = keeps the background readable for a reveal.

### Composition
Frame-within-frame (doorways, lockers) for observation and confinement. Negative space = something is about to fill it. Foreground obstruction = secrecy. Centered symmetry = control or menace. Leading lines into the doorway = tell the eye where the payoff will come.

---

## 3. Suspense and reveal toolkit

- **Plant the space early.** Show the doorway, corridor or window in the establishing wide shot, so when something appears there the viewer already knows where to look (Hitchcock's bomb under the table).
- **Withhold, then pay off.** Show the reaction before the cause; silhouette before face; feet, shadow or sound before the body.
- **Tighten as tension rises.** Wide, then medium, then close-up, then extreme close-up. Lenses get longer and depth of field gets shallower across the build. Release with a wide or low-angle reveal.
- **Rack focus to the background** while characters talk in the foreground, so the audience sees the threat before they do.
- **Silence before the reveal.** Drop the ambience and hold for a beat. Then hit with one sound: footsteps, a door, a bass hit.
- **Slow motion only for the reveal** (about 50%), so it stands apart from the real-time dialogue.
- **Low angle plus backlight plus haze** turns an ordinary walk into a legend's entrance.
- **End on a question, or on eye contact with the lens.** Then cut to black and a title card added in code.

---

## 4. Prompt law (Higgsfield / Seedance / Kling)

English only. Order, top to bottom:

```
STYLE: [format 9:16 or 16:9 · grade · grain · lighting doctrine · realism level]
CHARACTERS: [@name: locked descriptors from the reference image, same wardrobe throughout]
SCENE: [where and when, plus exact blocking: who sits where, where the door is relative to camera]
CUT 1 — [size, __mm lens feel, angle, ONE move, duration]: [beat-accurate action, eyeline, breath, the dialogue line in quotes with delivery, light behaviour, diegetic SFX]
CUT 2 — ...
CONSTRAINTS: no on-screen text, no subtitles, no logos, no extra people, faces match references, natural lip-sync, single location, consistent lighting direction
```

Rules:
- Spell out actions ("leans forward, elbows on knees, rubs palms together, glances at the door"), never just "he's nervous".
- Give each dialogue line its speaker, the exact words in quotes, and how it's delivered (whispered, deadpan, voice cracking).
- For realism use concrete lens and light wording ("85mm lens feel, hard side light from a single fluorescent tube"). Avoid empty prestige words like "epic" or "masterpiece".
- Continuity phrases: "same subject and wardrobe as the reference", "same lighting direction throughout", "continue from the first frame".

---

## 5. Generating on Higgsfield (MCP)

- **Dialogue with lip-sync:** `seedance_2_5` (multi-cut, native audio) or `kling3_0` (multi-shot, `sound:on`). Check `models_explore(action:'get')` for durations and media roles first. Prefer one envelope of 4–15s per scene unit.
- **Reference people:** upload one clear, front-facing photo per person. If the sandbox upload is blocked, use `media_upload_widget`. Map each image to a named character in the prompt. Remind the user that everyone shown must consent.
- **Hard reveal shots:** generate them as their own clip. For maximum control, first make a start frame with `gpt_image_2_x` (same location and lighting), then run image-to-video with one move.
- Always `get_cost:true` first. Use batch tools for independent clips, then `jobs_wait`, then one `show_generation_by_ids`. If a submission times out, check the balance and history before resubmitting.
- Claude often can't download results from Higgsfield's CDN. The user checks the clips, or attaches them back for stitching.

---

## 6. Deliverable format

1. **Beat sheet** (one line per beat plus the feeling it produces).
2. **Shot table:** # · time · size · lens · angle · move · light · action/dialogue · why.
3. **Copy-ready prompts**, one per envelope.
4. **Finishing plan:** cut order, sound design beats, title card text.