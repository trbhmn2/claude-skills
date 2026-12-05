---
name: "strokecity-insta-post"
description: "Make on-brand Stroke City FC Instagram posts, Reels, stories and carousels (score cards, matchday, signings, video slides, and editorial words-behind-the-players photo posts, good-vibes carousels, weather/called-off posts, AI-generated narrative Reels with a full cinematic shot plan, and a matching cover image for every Reel) in the editorial purple/gold/carbon style: full-bleed photos, huge type behind the players, no banners or frames."
---

# /strokecity-insta-post

Builds Instagram content for **Stroke City FC** (@strokedihcityfc), an amateur Sunday-league club in St Andrews. Graphics are built in code (HTML → headless Chromium → PNG, then ffmpeg for video) so text, colours and numbers are always exact. When the CraftApps engines are connected (section 7), they handle animation, timeline assembly, photo grading and audio, and their project files are delivered so the user can tweak them by hand. AI generation (Higgsfield) is used only for footage that cannot be filmed, never for typography.

Invoke like: `/strokecity-insta-post full time 5-3 vs FC BPM, use this photo` or `/strokecity-insta-post matchday tomorrow 13:30 vs DLL with this video`.

---

## 1. Brand spec (never deviate)

| Token | Value |
|---|---|
| Purple (primary) | `#5C1F8A` |
| Purple neon glow | line `#b06cff`, glow `0 0 12px 3px #8a3ddc, 0 0 30px 6px rgba(92,31,138,.9)` |
| Gold | `#D6B04E` (rules, outlines), `#F2D26E` (type) |
| Carbon background | `#08070C` → `#0C0A12` for shades, fades and photo-less slides (radial `#2e1050 → #130a20 → #08070C`) |
| Light accent text | `#e6c8ff` with purple glow (hashtags, CTAs) |
| Display font | Bebas Neue, all caps, letter-spaced |
| Body font | Barlow Condensed 600/800 |
| Never | rounded, bubbly or comic fonts |

**Names:** Stroke City (primary), Stroke FC. Founded 1969. League: Liga Dominical / Sunday League.

**Crest (inline SVG, reuse everywhere):**
```html
<svg viewBox="0 0 120 140" width="64" height="75"><path d="M10,8 L110,8 L110,70 Q110,112 60,134 Q10,112 10,70 Z" fill="#fff" stroke="#D6B04E" stroke-width="7"/><clipPath id="sh"><path d="M14,12 L106,12 L106,70 Q106,109 60,130 Q14,109 14,70 Z"/></clipPath><g clip-path="url(#sh)"><rect x="14" y="12" width="92" height="22" fill="#fff"/><rect x="26" y="34" width="16" height="100" fill="#5C1F8A"/><rect x="52" y="34" width="16" height="100" fill="#5C1F8A"/><rect x="78" y="34" width="16" height="100" fill="#5C1F8A"/></g><text x="60" y="28" text-anchor="middle" font-family="Bebas" font-size="17" fill="#5C1F8A">STROKE CITY</text><rect x="40" y="76" width="40" height="17" fill="#fff"/><text x="60" y="90" text-anchor="middle" font-family="Bebas" font-size="16" fill="#5C1F8A">1969</text></svg>
```

**Signature visual system: EDITORIAL (since 2026-11-22).** The club looks like a big-club social team (Man City / Champions League editorial posts), not a flyer. **Banners are retired:** no gold double frame around the canvas, no solid top/bottom bars, no gold-framed media windows, no boxed panels. Old posts with frames are the v1 look; don't make new ones.
- **Full-bleed photo or clip, always.** The image *is* the layout. Grade it (cinematic, slightly cool, lifted blacks, light grain) instead of decorating it.
- **One huge headline, integrated with the photo:** Bebas Neue, gold `#F2D26E` (gold gradient + soft-light texture for hero words), purple glow `0 0 36px rgba(138,61,220,.75), 0 0 92px rgba(92,31,138,.95)`. It sits **behind the people** (cut-out layer on top, format G) or in clean sky/floor. One word or two short lines.
- **Optional echo word:** a second word as a thin outline (`-webkit-text-stroke` 2–3px at 1080, transparent fill) above or below the hero word, in white or a tint that suits the scene (icy blue for weather, gold for celebrations). Example: `FROZEN` outline over solid `CANCELLED`.
- **Crest small, top centre** (84x98 at 1080) with a purple drop-shadow glow. Kicker under it: Bebas ~56px white (`STROKE CITY <gold>vs</gold> BMC`) + an optional Barlow 600 ~22px letter-spaced detail line (date · kick-off).
- **Atmosphere shades, not bars:** a dark purple-carbon gradient at the top (`rgba(12,8,22,.86)` → transparent) so gold reads on bright skies, and a carbon fade at the bottom (`rgba(8,7,12,.88)` → transparent, ~410px) for the caption. Never a hard edge.
- **Caption:** one sentence, Barlow Condensed 600 40px white, centred, with a short purple neon rule (150px) above it. Footer: `STROKE CITY FC` (gold, Barlow 600 23px, `.3em`) left, one hashtag or slide counter (lilac glow) right.
- **Big gold-outlined numbers** (`color:#5C1F8A; -webkit-text-stroke:5-6px #F2D26E`) for scores and kick-off times stay, but set into the photo like the headline, not in a bar.
- **Text never sits over faces.** Heads may overlap the lower 25–35% of a headline's cap height (that's the "behind" effect); nothing ever covers a face. Check faces in a frame grab before rendering.
- Keep **40px+ margins** from the canvas edge for every glyph (there's no frame to hide sloppy edges any more).

## 2. Tone of voice

Cheeky, laddish, self-aware double-entendre (the club name is the joke). Keep it playful, never explicit.
- Core slogan: **LET'S GET STROKING BOYS**
- Also: "Get VERY keen!", "Be there or be square"
- Hashtags: **#getstroked**, **#justkeepstroking**, **#strokedat**. On carousels, use exactly one per slide and don't repeat it on adjacent slides.
- Pun patterns: "stroke of genius", "stroked to perfection", "the [opponent] Stroke-Down" (showdown), "BPM stroked".
- Running gag: bananas.
- Never invent a score, result, scorer or venue. Ask, or leave it out.

---

## 3. Workflow

0. **Check for the CraftApps engines.** Look for MCP tools whose names contain `effectcraft`, `filmcraft`, `photocraft`, `lightcraft`, `soundcraft` or `vectorcraft` (local servers on the user's Mac are proxied into the session, usually under a `mcp__remote-devices__` prefix; `get_device_info` → `localMcpServers` shows their state). Note which are available, then follow section 7 for those steps. If none are available, use the HTML + ffmpeg pipeline below. Never block a post waiting for an engine.
1. **Read the inputs.** Run `ffprobe` on videos (size, duration and **rotation side-data**: phone clips at 1024x576 with rotation -90 are portrait). Grab a frame grid with ffmpeg and look at it before choosing a layout. Check the photo size and where the faces and empty space are.
2. **Pick the format** from section 4. Match the canvas to the destination:
   - Feed photo/score card: **1080x1350 (4:5)**
   - Reel or story: **1080x1920 (9:16)**
   - Carousel: every slide matches **slide 1's ratio** (for example a 1600x1200 landscape photo makes every slide 1600x1200)
3. **Set up once per session:**
   ```bash
   W=<scratch>/sc; mkdir -p $W && cd $W
   npm i @fontsource/bebas-neue @fontsource/barlow-condensed playwright
   pip install --break-system-packages -q rembg onnxruntime fonttools brotli   # rembg only for cutouts
   python3 -c "from fontTools.ttLib import TTFont as T;f=T('node_modules/@fontsource/bebas-neue/files/bebas-neue-latin-400-normal.woff2');f.flavor=None;f.save('bebas.ttf')"   # TTF for ffmpeg drawtext / engine text layers
   ```
   Chromium: `executablePath: '/opt/pw-browsers/chromium-*/chrome-linux/chrome'` (glob it). Never run `playwright install`.
4. **Write the HTML overlay**: fonts via `@font-face` pointing at `node_modules/@fontsource/...woff2`. Render it with Playwright (`await document.fonts.ready`; use `omitBackground:true` for transparent overlays).
5. **Composite** with ffmpeg (section 5), or animate and assemble with EffectCraft and FilmCraft (section 7).
6. **Check every output.** Read a downscaled frame or a contact sheet. Look for text touching the canvas edge, words orphaned on their own line, faces covered, and progress bars that don't animate. Fix, re-render and check again before sending.
7. **Deliver** with SendUserFile, plus a ready-to-paste caption in the brand voice and one-line posting tips (crop/cover warnings). When an engine was used, also deliver its project file (`.ecproj` / `.fcproj` / `.psd` / `.lcpreset`) so the user can tweak it in the app.
   **Any Reel with Higgsfield footage** follows format J: the shot plan table (camera, lens, move, light, timing for every shot) comes first and is shown to the user before any paid generation, and every prompt is built from its row.
   **Every Reel also ships a cover** (format I): `cover.png` (1080x1920) + `cover-grid-preview.jpg` (its 3:4 grid crop), saved next to the Reel.

---

## 4. Formats

All formats use the editorial system in section 1. **Format G is the house default**; A–E are G adapted to a job.

### A. Full-time score card (feed, 4:5)
Full-bleed team or action photo with the top shade. Kicker `FULL TIME · SUNDAY LEAGUE` under the crest. The score is the hero: huge gold-outlined `3–2` (180–240px) behind the players like a format G headline, with `STROKE CITY vs DLL` as the kicker line. Caption = the one-line story (MOTM goes here). *With EffectCraft: animate the score counting up and the type fading/scaling in, as a 5s Reel version.*

### B. Photo with result (carousel slide 1 or feed)
Format G with the result in the kicker (`STROKE CITY <gold>5–3</gold> FC BPM`) and a pun or feeling as the headline (`BPM / STROKED.`). Footer shows the slide counter `01 / 05`. *With LightCraft: grade the photo with the club preset first.*

### C. Matchday Reel (9:16, from a supplied clip)
The clip goes **full-bleed 1080x1920** (crop to fill, never a window). Top shade + crest + `MATCHDAY` headline (gold, ~220px) in the top safe zone (y 250–700), `STROKE CITY vs OPP` kicker. Bottom fade with the big outlined kick-off time on the left and `TOMORROW` / `SUNDAY 1 NOV · KICK-OFF` / `COME DOWN & SUPPORT THE BOYS` (lilac glow) on the right, inside y < 1600. Make its cover with format I (not a frame of the video), and tell the user to set it with "Edit cover".

### D. Story (9:16) with a landscape clip
Fill the canvas with a **blurred, darkened, graded copy** of the clip; the sharp clip sits full-width (1080x608 at y540) with soft feathered edges (no gold rules). Title in the safe zone above it: kicker `STROKE CITY PRESENTS`, big gold title (`THE BPM STROKE-DOWN`), subtitle `STROKE CITY VS FC BPM`. Optional music-player card under the clip as a frosted-glass panel (backdrop blur, 12% white, no border): crest art, track title + gold `E` badge, `STROKE CITY FT. THE BOYS`, `▶ NOW PLAYING`, animated gold progress bar with a live `MM:SS` counter (section 5). Footer CTA (`COME WATCH THE STROKE-DOWN` / `TOMORROW · 13:30 KICK-OFF`). Suggest an @mention sticker of the opponent and a poll. Keep it **marketing the game**, not a diss.

### E. Carousel video slide (portrait clip in a landscape frame)
Canvas = slide 1's size (for example 1600x1200). The portrait clip (608x1080 at y60) sits on a **blurred, darkened full-bleed copy of itself** with a soft shadow, no gold window. **Alternate sides** slide to slide (x=70 or x=W-678). The text column takes the rest, no panel box: crest + `STROKE CITY · SUNDAY LEAGUE` + counter `02 / 05`, the player NAME (gold, 210px, glow), the punny subheading (white 74px; **manual `<br>`s so no word is orphaned**), 2 lines of description (Barlow 600, 40px, `#d9cfe6`), then one hashtag (lilac glow 62px). Tell the user to tap the expand icon so slides aren't cropped to square.

### F. Player card / "new signing" pack opening
Card (900x1260) in the club's own shield shape: a purple-to-carbon gradient with a carbon texture and a gold double outline. **Do not copy EA FC's gold card design or logos.** Left column: overall (170px gold gradient), position, flag (draw it in SVG), crest. Player cut-out top right (rembg `u2net_human_seg`, mask out bystanders, fade the bottom). Name bar between neon rules. 6 stats in a 3+3 grid split by a gold line. Real stats are white; joke stats (STROKE, DIH, GOAT) are lilac with a glow. Footer `STROKE CITY · LIGA DOMINICAL`, kept inside the inner border where the shield tapers.
The reveal-frame set (1080x1920): `01-pack` (a gold/purple diagonal pack with the crest and `NEW SIGNING`), `02-nation` (flag + rays), `03-position` (huge neon `GK`), `04-club` (crest), `05-card-vertical`, plus the card as a transparent PNG.
Walkout: generate one 9:16 start frame with `gpt_image_2_5`, using a face headshot and a full-body kit photo as references. Then run Kling 3.0 image-to-video (8s, pro, sound off) with this motion prompt: walk out of a purple-lit tunnel through haze, stop, look into the lens, signature point, gold sparks, slow low-angle push-in, no text.
**Assembly:** with EffectCraft + FilmCraft, build the whole pack opening yourself (section 7). Without them, give the user the CapCut timeline (pack 0–2.5s with shake and flash, then reveals ~1.5s each with flash cuts, then the walkout, then the card slam) and tell them to use pack-opening audio from Instagram's library, not EA's.

### G. Words behind the players (editorial photo post / "good vibes" carousel)
A big headline sits **behind** the people in the photo: the top of the type is in the sky or trees, and heads and shoulders overlap its lower part. This is the big-club editorial look (the reference is a Champions League "First Goal" poster), done in house colours. Use it for team photos, thank-yous, end-of-season posts and "good vibes" carousels. It's also a classier option for format B. **Examples:** `examples/format-H-frozen-cancelled.jpg` is the current editorial look (2026-11-22). `examples/format-G-team-behind-type.jpg` (slide 1) and `examples/format-G-split-around-occluder.jpg` (headline split around a pole) show the type-behind-players placement but **predate the editorial switch: ignore their gold frame**. **First delivered: 2026-11-09 Spartans "good vibes" carousel** (`Instaposts/2026-11-08 Spartans 4-3/carousel_good_vibes/`).

**Canvas:** 1080x1350 (4:5), every slide the same. Layer stack, bottom to top (keep each one as its own layer in the delivered PSD):
1. **Photo:** cropped to 4:5. With PhotoCraft, give digital phone shots a light film grade so they match film photos: curves `[[0,16],[64,62],[128,130],[192,196],[255,247]]`, `photoFilter warming85 density 12`, hue/sat `-8`, flatten, `filter.noise.addNoise amount 3.2 gaussian monochromatic`.
2. **Purple sky shade:** `linear-gradient(to bottom, rgba(19,10,32,a), rgba(30,12,52,a*.55) 55%, transparent)` down to about y 700–820. `a` is 0.5–0.6 on bright skies and 0.3–0.35 on dark trees. It keeps the gold readable.
3. **Headline:** Bebas Neue, all caps, gold `#F2D26E`, `line-height .86`, fixed size 200–250px (**don't fit-to-width**: Bebas is condensed, so fitting the width makes it far too tall), `white-space:nowrap`. Glow: `text-shadow: 0 0 18px rgba(138,61,220,.55), 0 0 46px rgba(92,31,138,.85), 0 6px 28px rgba(8,7,12,.45)`. Two lines, for example `THANKS FOR / COMING`, `GOOD JOB, / BOYS`, `WHAT / A DAY.`, `LET'S GO, / GUYS.`
4. **Cut-out:** the people (or a prop) as a transparent PNG at canvas size, placed on top of the headline. Only slides where the type actually meets a subject need one.
5. **Crest + caption:** (no frame since 2026-11-22). The crest (84x98) top centre at y 64 with a purple drop-shadow glow. An optional kicker under the crest at y 182 (Bebas 58px, white, score in gold, for example `STROKE CITY <b>4–3</b> SPARTANS`). A bottom carbon gradient (400px, `rgba(8,7,12,.82)` → transparent). A short purple neon rule (150px) at bottom 200. The caption in Barlow Condensed 600 40px white at bottom 126. The footer at bottom 62: `STROKE CITY FC` (Barlow 600 24px, gold, `.3em`) on the left and the slide counter `01 / 04` (lilac glow) on the right.

**Placing the headline:** measure the head line from the cut-out mask (first opaque row in each column). Put the last line so heads cover about **25–35 % of its cap height**: enough to read as "behind", not enough to lose the word. Keep the first line fully clear. Keep the crest, kicker and headline from touching, and keep every glyph ≥ 40px from the canvas edge.

**Thin occluders** (a pole, a flag, the elf mascot's striped legs): never let one sit over a letter, because it reads as a missing letter ("LE'S"). **Split the headline around it** instead. Measure the occluder's x-range from its mask, right-align the first word so it ends ≈ 15px left of it, and left-align the rest ≈ 20px right of it, for example `LET'S │ GO, / GUYS.` The occluder then becomes the divider.

**Copy tone for good-vibes posts:** warm, simple, no stroking puns, no goal talk unless asked. Mention the result once (kicker on slide 1 + caption), and keep the rest about the people: thanks for coming, good job boys, what a day, let's go guys / same time next week.

**Cut-out recipe (tested 2026-11-09):**
- PhotoCraft 0.13 `select.subject` / `layer.removeBackground` **grabbed half the background** on a 17-person group photo. Don't rely on it.
- `rembg` `u2net_human_seg` dropped some heads, and `isnet-general-use` holed a face. **The union of the two, then close + fill holes, was clean:**
  ```python
  from rembg import remove, new_session; from scipy import ndimage as nd; import numpy as np
  a=np.array(remove(im,session=new_session('u2net_human_seg')))[:,:,3]>128
  b=np.array(remove(im,session=new_session('isnet-general-use')))[:,:,3]>128
  m=nd.binary_fill_holes(nd.binary_closing(a|b,iterations=6))   # then drop blobs < 20k px, blur edge ~1.5px
  ```
- **For a single prop/person**, keep only the connected component under it. If a re-crop breaks the mask, compute it on an earlier good crop, paste it into full-image coordinates, and apply the same crop/scale transform to the mask.
- Always check the mask over magenta (`#ff00ff`) before using it.

**Fitting a wide photo into 4:5 without cutting people off:**
- Add height rather than cropping faces. Don't use Higgsfield outpaint (it invents people).
- **Sky (top):** PhotoCraft `edit.contentAwareFill` with auto sampling put grass and trees in the sky, and even custom sky-only sampling left a seam and coloured specks. **What worked:** stretch only the pure-sky rows (above the tallest tree) vertically to the new height, blend in a Gaussian-blurred copy that gets stronger toward the top, then let the purple shade sit over it. Mirroring the sky also flips any tree tips, so don't.
- **Grass (bottom):** stretch the bottom grass band (out-of-focus foreground hides the stretch) plus a light progressive blur. Poles and legs simply continue downward.
- If the user names who must be in the photo (for example "both defenders marking #23"), pick the crop that includes them first, then extend to 4:5.

**Assembly:** render each text layer as a transparent 1080x1350 PNG with Playwright (Node ≥ 20). Build the slide in PhotoCraft: `doc_new 1080x1350`, `doc_place` each PNG at `center [540,675] scale 100` in stack order, name each layer (`layer.setProps name`), `doc_save .psd` + `doc_export .jpg quality 95`. Deliver the JPGs plus the layered PSDs so wording can be changed by hand.


### H. Weather / called-off (frozen, waterlogged, snowed off)
Format G with the weather *built into the photo*. **Example:** `examples/format-H-frozen-cancelled.jpg` (2026-11-22, BMC game off, frozen pitch; layered PSD in `Instaposts/2026-11-22 BMC cancelled/`). Headline = the outcome (`CANCELLED`, `POSTPONED`) in solid gold; echo word = the cause (`FROZEN`, `WATERLOGGED`) as an icy-white outline above it. Kicker: `STROKE CITY vs OPP` + `SUNDAY 22 NOV · 10:30 KICK-OFF`. Caption: the lads turned up anyway (warm, self-aware, no blame).

**Frozen-pitch recipe** (PhotoCraft 0.23 headless via `photocraft-cli serve`, numpy for masks; work at 2160x2700, export 1080x1350):
1. Crop + resize in PhotoCraft (`image.crop`, `image.imageSize`). If the photo needs height, extend the top with a PhotoCraft `filter.render.clouds` sky (`#aab2be`/`#e6e9ee`, rendered at 1/4 size, upscaled, blur 14) and dissolve the tree tops into it over ~260px (freezing fog). Never stretch rows that contain trees (it streaks).
2. Winter grade on the background: `hueSaturation` sat -28, greens sat -70 light +12, yellows sat -60; `colorBalance` shadows [-8,0,14] mids [-10,0,12] highs [-4,0,8]; `curves` [[0,26],[64,70],[128,138],[192,205],[255,250]]; `photoFilter cooling80` 22. The people get a lighter copy (sat -12, cooling 9) so skin stays alive.
3. People matte: rembg union (format G). PhotoCraft 0.23 `select.subject` selected the pitch instead of an 8-person group, so don't use it. Remove green grass from the matte (hue 65–170°, sat > .10, L < .55).
4. Frost: turf mask by hue below the horizon. Frost colour ≈ `#e8eff9`, alpha ≈ .55 + .36·distance (whiter far away) + cloud-patch variation. PhotoCraft crystal texture (`clouds` → `addNoise 60` → `crystallize 7` → `emboss 2/160` → `levels 90/200`) must **fade out with distance**: at full strength it tiles visibly on the far pitch. Keep the original shading (L/median clipped .55–1.12) so contact shadows survive, and add white blade tips up close from a high-pass of the photo.
5. Rime on the treeline: white where the tree high-pass is bright, ≤ .7 alpha.
6. Snow: three PhotoCraft plates (50% grey fill → `addNoise` gaussian mono 64–72 → `threshold 250` → made at 1/1, 1/3, 1/10 size and upscaled → blur .7/1.7/4.5 → `motionBlur -74°` 7/18/22), blended **Screen**. The far plate goes under the headline; mid and near go over the people with the people matte cut out (no flakes on faces). Modulate density with a clouds plate so it isn't a uniform starfield.
7. Headline: gold gradient `#fff0b0 → #F2D26E → #D6B04E → #a8792a` with the softened crystal texture (`soft-light`), a white copy 12px higher and blurred 1.3px *under* it as a snow cap, and the purple glow behind.
8. Assemble in PhotoCraft (`doc.place` each layer, `layer.setProps` name + blend), add an Overlay film-grain layer (50% grey + `addNoise 6`, 35%), save `.psd` + `.pcraft`, and export JPG q95 at 2160 and 1080.

**Higgsfield gate:** only if the PhotoCraft frost doesn't convince, quote the cheapest image-edit model for a *pitch-only* plate (people masked back in from the original), ask first, and never regenerate people.


### I. Reel cover (every Reel, and retro-fitting old ones)
Why: the profile grid crops Reels to 3:4, and covers made from video frames had text at different sizes and positions, so the grid looked messy next to the 4:5 feed posts. Format I is one fixed cover template in the editorial look, so every Reel tile matches the feed. **Templates:** `templates/reel-cover.html` + `templates/render-cover.mjs`. **Example:** `examples/format-I-reel-covers-grid.jpg` (2026-12-05: six covers in a mock profile grid next to the feed posts).

**Naming rule (Taner):** a cover is named after **the game the Reel is about** (fixture, date, score or kick-off), never the Reel's own title. "Who is he?" became `MATCHDAY · STROKE CITY vs JJ BRUCKOFF`. Only a Reel with no game gets its own title (`THE AURA`).

**Fixed type scale** (all text in y 300–1180; empty slots collapse upward; any line wider than 960px shrinks to fit, never grows):
| Slot | Example | Style |
|---|---|---|
| Crest | | 84x98 at y 300, purple glow |
| Kicker | `STROKE CITY <b>vs</b> JJ BRUCKOFF` | Bebas 60 white, `<b>` = gold |
| Detail | `SUNDAY 15 NOV · KICK-OFF` / `SUNDAY LEAGUE` | Barlow 600 26px, `.3em` |
| Headline | `FULL TIME` / `MATCHDAY` / `STROKENHEIMER` | Bebas 190 gold gradient + glow, one line |
| Number | `2–6`, `15:00` | 260px purple with 6px gold outline |
| Rule + caption | `That's tough, boys.` | neon rule 150px, Barlow 600 40px |
| Hashtag | `#GETSTROKED` (default) | Barlow 600 28px lilac glow |

**Photo:** a full-bleed, lightly graded frame **from the Reel itself** (ffmpeg: `scale=1080:1920:flags=lanczos,curves=all='0/0.035 0.5/0.5 1/0.97',colorbalance=bs=0.025,eq=saturation=0.95,noise=alls=5:allf=u`). Use the raw clip rather than the edit when the edit has burned-in captions. Faces must sit **below y 1180**, because the text block fills the top. When the subject is high in the frame, set `dy` (px) to slide the photo down: its top fades into a blurred copy of itself. Raise `fade` (default 280, in the photo's own pixels) to hide a burned-in badge near the top. A dark purple shade runs to about y 1250 so the type always reads. Only `People/strokers` faces may be prominent; never pick a frame featuring non-players.

**Render** (from the session folder with `node_modules`, Node 22):
```bash
cat > spec.json <<'J'
{"photo":"frame.png","dy":660,"kicker":"STROKE CITY <b>vs</b> JJ BRUCKOFF","detail":"SUNDAY 15 NOV · KICK-OFF","headline":"MATCHDAY","number":"15:00","caption":"Kick-off on the stroke of three."}
J
CHROME=$(ls -d ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome | head -1) node <skill>/templates/render-cover.mjs spec.json cover.png
ffmpeg -y -i cover.png -vf "crop=1080:1440:0:240,scale=540:720" cover-grid-preview.jpg
```
**Check:** read `cover-grid-preview.jpg`. All text must be whole, no face may be under text, and nothing may sit where the view count (bottom-left) or Reel icon (top-right) goes. For several covers, also make a mock 3-column grid with existing feed tiles and check that crest, kicker and headline line up across tiles.

**Posting:** on the Reel, ⋯ → Edit → Edit cover → add from camera roll → `cover.png`, and keep the centred profile-grid crop. This works on already-posted Reels, so old Reels can be retro-fitted.

### J. AI-generated narrative Reel (Higgsfield shot plan → prompts)
Use for any Reel whose footage is generated (Seedance and similar): parodies, skits, matchday hype films. Taner wants every shot planned like a real shoot, and he wants to **see the plan**: camera, lens, move, light and timing for each shot, before any credits are spent. Load the `cine-director` skill for the craft vocabulary if it's available. **Reference builds:** `Instaposts/2026-12-06 Crotchdale/reel-strokenheimer/` (STROKENHEIMER, an Oppenheimer parody; `shot-plan.md` + `prompts.json`) and `Instaposts/2026-11-29 Beavers/reel-beaver-alarm/`.

**Step 1: beats.** One line per beat with the feeling it should land (absurd gravitas → the joke lands → dread → release → celebration). Mark **the turn** (where the music or the mood flips) and the end-card shot.

**Step 2: shot plan table.** One row per shot, all columns filled. This table is the deliverable the user approves.

| Shot | Dur | Size / angle | Movement | Lens | Camera + stock | Light | Framing / action | Sound | Why |
|---|---|---|---|---|---|---|---|---|---|
| A1 | 6s | Medium-wide / eye level | Slow dolly push-in | 35mm | Alexa 65, Hasselblad Prime 65, Kodak Double-X 5222 B&W | One practical pendant lamp, hard, haze | The lead's back to camera at the DR. STROKENHEIMER board, finishes a line, turns to stare into the lens | Chalk, floorboards, lamp hum | Plants the "genius" + the title |
| F1 | 4.5s | Wide / low, from the table end | Locked-off (tripod) | 24mm | Alexa Mini LF, Signature Primes | Foggy dawn, backlit | Committee in suits at a table on the touchline; One member whispers "Three… two… one…"; the lead far off at 45° to the ball | Wind, crows, whisper with PA echo | Dread before the turn |
| F2 | 3.5s | Medium full / ground level, side-on | Tracking alongside, real-time | 50mm | Alexa Mini LF, Signature Primes | Same dawn | Curved 4-step run-up, plants left foot, inside-of-the-foot strike, follow-through; ball lifts with spin toward the goal | Studs on wet grass, one deep thud | The trigger |
| G1 | 5s | Medium-wide / low, behind the net | Locked-off | 85mm | Alexa Mini LF, Signature Primes | Dawn fog | Ball visible the whole way from his boot, bending into the top corner; net bulges; practical purple smoke charge | Whistle, swish, whoomp | The payoff, physics readable |

Then add, under the table:
- **Camera path & timing:** a short paragraph on how the moves flow into each other and how long each holds (for example "slow push-in 6s to establish → locked-off dread 4.5s → real-time tracking strike 3.5s → static long-lens payoff").
- **Monotony check:** no three shots in a row share size + move.
- **Continuity check:** where the cut is a match on action (strike → ball in flight), the next shot starts where the last one ended. Spell out the ball, body or prop path so nothing appears from nowhere.
- **Music map:** where each track enters and exits, and what lands on the turn.

**Step 3: plug each row into its Higgsfield prompt.** The prompt is built from the row, in this order, every time:
```
STYLE: 9:16 vertical. Shot on <camera body> with <lens series>, <film stock / grade>: organic grain, halation, natural skin texture with pores, practical motivated light only, 24 fps with natural 180-degree-shutter motion blur. Real footage from a <genre>; not CGI, no beauty smoothing.
CHARACTERS: <Name> = image N; his face must look exactly like the real person in his reference photo. <wardrobe>.
SCENE: <location> from image M (plate with no people), exactly as in image M.
CUT 1 - <size>, <lens>mm lens, <angle>, <movement>, <duration> seconds: <one clear action, physically spelled out>.
SOUND: <diegetic sound, dialogue in quotes>. No music.
CONSTRAINTS: no on-screen text or subtitles, no logos except on the kit, nothing on heads, no extra people, realistic physics, natural lip-sync.
```
One generation may hold two CUTs when they share a location (F1 + F2 above). Keep one action per cut.

**Look presets (named gear is what kills the AI look):**
| Look | Camera + lens | Stock / grade |
|---|---|---|
| Prestige B&W drama | ARRI Alexa 65 + Hasselblad Prime 65 | Kodak Double-X 5222 |
| Naturalistic colour | ARRI Alexa Mini LF + Signature Primes | Muted true-to-life colour, slightly underexposed, no HDR |
| Macro / slow-motion insert | Phantom Flex4K + Laowa 24mm probe | Black void, practical fire or smoke |
| Phone / vlog bit | iPhone handheld, 1x main lens | Natural phone look, slight shake |

**Rules learned the hard way:**
- **Plates first:** generate empty location plates (GPT Image, same camera + stock words, real wear and imperfections, *no people*), check them, then reuse them as image refs in every shot set there.
- **Likeness:** tight 1024² face crops from `People/strokers/<Name>/refs/`. Say "must look exactly like the real person in his reference photo". No hair, emotion or expression descriptors, nothing on heads, and at most about 3 faces sharing a close shot. Never non-players.
- **Effects are practical:** a burning ball, an air-mortar smoke charge, real flame. Never "glowing energy" or "CG particles".
- **Physics in words:** describe the run-up angle, plant foot, contact surface, ball path and where it lands. Vague action gives a right-angle run at the ball and a ball that appears in the net.
- **Readable text** (titles, cards, phone screens, chalk you can't fix) is rendered in code and laid over the clip, never drawn by the model.
- **Cost + ask:** Seedance 2.5 `omni_reference`, `draft:true`, 480p, native audio costs about 3 credits per second. Quote the total from the table's durations and ask before generating. Higgsfield runs 3 jobs at once, and "Out of credits" usually means that limit. Finalise at 1080p via `draft_job_id` (within 7 days) only if asked.
- **Deliver** `shot-plan.md` (the table, path & timing, music map, job ids) and `prompts.json` (one prompt per row) with the Reel, the edit project and its cover (format I).

---

## 5. ffmpeg recipes (tested)

**Clip + blurred background + overlay PNG (legacy windowed Reel; for the editorial format C scale the clip to fill 1080x1920 instead):**
```bash
ffmpeg -y -i IN.mp4 -loop 1 -t $DUR -i overlay.png -filter_complex "\
[0:v]split[a][b];\
[a]scale=1080:1920,boxblur=30:3,eq=brightness=-0.3:saturation=1.1[bg];\
[b]scale=754:1340:flags=lanczos,unsharp=5:5:0.6[fg];\
[bg][fg]overlay=163:292[v1];[v1][1:v]overlay=0:0:shortest=1,fade=t=in:st=0:d=0.3,format=yuv420p[out]" \
 -map "[out]" -map 0:a -t $DUR -c:v libx264 -crf 18 -preset medium -r 24 -c:a aac -b:a 192k -movflags +faststart OUT.mp4
```
The overlay PNG must be transparent where the clip shows; its shades and fades are semi-transparent gradients (no opaque bars).

**Landscape clip into a 9:16 story with blurred fill:** crop the centre of the source to 9:16 for the background (`crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920,boxblur=28:3,eq=brightness=-0.32`). Scale the foreground to `1080:608` and overlay it at `0:540`.

**Portrait clip on a landscape carousel slide:**
```bash
"[0:v]scale=608:1080:flags=lanczos[v];color=c=0x08070C:s=1600x1200:r=30:d=$DUR[bg];[bg][v]overlay=$X:60:eof_action=repeat[a];[a][1:v]overlay=0:0:shortest=1,format=yuv420p[out]"
```
ffmpeg auto-applies the phone rotation, so don't add `transpose`.

**Animated progress bar + elapsed timer** (do NOT use `drawbox w='...t...'`: it renders full width):
```bash
color=c=0xFFFFFF@0.25:s=740x8:r=24,format=rgba[cv];color=c=0xF2D26E:s=740x8:r=24,format=rgba[g];
[cv][g]overlay=x='-740+740*t/$DUR':y=0:eval=frame[strip];[v2][strip]overlay=170:1365:shortest=1,
drawtext=fontfile=bebas.ttf:text='%{pts\:gmtime\:0\:%M\\\:%S}':x=98:y=1354:fontsize=30:fontcolor=white@0.8
```
Make the static total-duration label use the same `MM:SS` format as the counter.

---

## 6. Gotchas learned the hard way

- **Always bound looped inputs:** `-loop 1 -t $DUR` on the image, `d=$DUR` on `color=` sources, `shortest=1` on the final overlay. Otherwise ffmpeg runs forever.
- **Instagram feed and carousel videos must be at least 3s.** Stretch short clips with `setpts=2*PTS` + `atempo=0.5` and present it as a slow-motion replay.
- **Grid crop:** the profile grid shows every Reel (and its cover) as a **3:4 centre crop**: only y 240–1680 of a 1080x1920 frame. Text above or below that gets cut ("NOW I AM" lost its top, a FULL TIME kicker vanished). The grid also draws the view count bottom-left and the Reel icon top-right. Format I keeps all text in y 300–1180.
- **Copyrighted audio** in supplied clips may be muted by Instagram. Suggest library audio as a fallback.
- **Higgsfield:** the sandbox usually can't PUT to `upload.higgsfield.ai` or download from its CloudFront CDN. Use `media_upload_widget` for inputs. Results can only be shown in the widget, and Claude cannot view them, so ask the user to check faces, text and limbs before posting. Preflight `get_cost:true`. If a batch submission times out, check `balance` and history before resubmitting so the user isn't charged twice. If a preset recommendation blocks submission, pass the returned `declined_preset_id`.
- **AI and text:** never let an image or video model render scores or names on a final asset. Render them in code (HTML or EffectCraft text layers).
- **Real people:** remind the user to check the player is happy with any face-swap or AI walkout before it's posted.
- **Unknown clips:** if the user doesn't describe a clip, give it a neutral caption and flag it rather than inventing what happened.
- **Brand fonts and colours everywhere, including "inspired by" designs.** When the user shares another club's post as a style reference, copy its layout idea, not its typeface or palette. Use Bebas Neue / Barlow Condensed and gold/purple/carbon (the user asked for this after a white Inter Tight version).
- **Playwright needs Node ≥ 20.** On taner-macmini `/usr/bin/node` is 18; the nvm Node 22 on the default PATH works. Don't override PATH in subprocess env, only add `NODE_PATH`.
- **Text over thin objects:** a pole/leg/flag crossing a letter reads as a missing letter. Split the headline around it (format G).

---

## 7. CraftApps engines (storytold / ArtCraft open-source apps)

The open-source **CraftApps** from github.com/storytold. Each one ships a CLI and an MCP server (`<app>-cli mcp`), and every menu action is a command with JSON params. **Status: alpha** (first commits October 2026). Use them when their tools are present, always check the rendered output, and fall back to sections 4–5 on any failure.

| Engine | Use it for | How |
|---|---|---|
| **EffectCraft** (motion graphics, AE-style) | Animated pack opening (shake, flare, reveal cards, card slam with gold shine sweep); animated score reveals; kinetic `MATCHDAY` titles; looping story backgrounds; Lottie export | MCP: `list_commands`, `describe_command`, `run_script` (AE-style JS: `app.project`, `comp.layers.addText(...)`, `layer.property("ADBE Transform Group").property("ADBE Position").setValueAtTime(...)`), `add_effect`, `add_keyframe`, `set_property`, `list_fonts`, `save_project`. CLI: `effectcraft-cli render --comp Main --out x.mp4`, `effectcraft-cli exec file.exportLottie '{"comp":"Main","path":"x.json"}' p.ecproj` |
| **FilmCraft** (NLE) | Assembling multi-clip Reels: pack-opening timeline (reveal stills + walkout + card), cuts on the beat, carousel clips trimmed consistently. Replaces "do it in CapCut" | MCP `filmcraft-cli mcp`; `filmcraft-cli commands` lists every command. Save `.fcproj` for the user |
| **LightCraft** (raw developer / photo library) | One consistent **Stroke City grade** across match photos (floodlit night vs bright day); contact sheets to pick the best group photo | `lightcraft-cli render photo.jpg -o out.jpg --set light.exposure=0.5`; build once and reuse `stroke-city.lcpreset` (lifted purples, warm golds, crushed blacks) |
| **PhotoCraft** (layered editor) | Batch-clean low-res phone stills; deliver a **layered PSD** of a graphic so text can be edited by hand | `photocraft-cli batch --actions grade.json --in raw --out graded`; `photocraft-cli run x.psd --cmd ... --out x.png` |
| **SoundCraft** (DAW, pre-alpha) | Duck music under crowd/pitch audio, whoosh/impact hits on reveal cuts, level the mix, bounce WAV, then mux with ffmpeg | `soundcraft-cli run --cmd 'mix.volume={"track":"Music","db":-8}' --bounce mix.wav` |
| **VectorCraft** (vector illustration) | Master crest and banner artwork as an editable vector; export crisp SVG/PNG/PDF at any size | `vectorcraft-cli run --in crest.vectorcraft --export crest.svg` |

Not used for posts: WordCraft, DeckCraft, GridCraft, CadCraft, FigCraft, ArtCraft (AI generation is done with Higgsfield; ArtCraft has no CLI).

**Recommended hybrid flow when engines are present:**
1. LightCraft grades the photos/stills with the club preset.
2. Static layouts are still designed in HTML (pixel-exact brand), exported as transparent PNG layers.
3. EffectCraft imports those layers and animates them. Use `run_script` to build the comp in one call, then render MP4 at the target size and fps.
4. FilmCraft assembles clips and animations into the final Reel.
5. SoundCraft is optional, for audio polish. ffmpeg does the final mux, `-movflags +faststart`, and the Instagram size and fps check.
6. Deliver the MP4 plus the `.ecproj`/`.fcproj` files.

**Discovery first:** command ids change while the apps are in alpha. Call `list_commands` (or `<app>-cli commands`) and `describe_command` before using a command. Don't guess ids.

**Setup (one-off, done by the user on their Mac; Apple silicon):**
```bash
#!/bin/bash
# install-craftapps.sh: downloads each app's macOS CLI from its latest GitHub release into ~/apps/craft
set -e; DEST="$HOME/apps/craft"; mkdir -p "$DEST"; cd "$DEST"
for app in effectcraft filmcraft photocraft lightcraft soundcraft vectorcraft; do
  url=$(curl -s https://api.github.com/repos/storytold/$app/releases/latest | python3 -c "import sys,json;a=json.load(sys.stdin).get('assets',[]);m=[x['browser_download_url'] for x in a if 'cli' in x['name'].lower() and 'macos' in x['name'].lower() and x['name'].endswith('.zip')];print(m[0] if m else '')")
  [ -z "$url" ] && { echo "!! $app: no macOS CLI zip found, check its Releases page"; continue; }
  echo "-> $app"; curl -sL "$url" -o "$app.zip"; mkdir -p "$app"; unzip -oq "$app.zip" -d "$app"; rm "$app.zip"
done
xattr -dr com.apple.quarantine "$DEST" 2>/dev/null || true
find "$DEST" -type f -name "*-cli" -perm +111
```
Then add each printed path to `~/Library/Application Support/Claude/claude_desktop_config.json` and restart Claude Desktop:
```json
{ "mcpServers": {
  "effectcraft": { "command": "/Users/<you>/apps/craft/effectcraft/effectcraft-cli", "args": ["mcp", "--autosave"] },
  "filmcraft":   { "command": "/Users/<you>/apps/craft/filmcraft/filmcraft-cli",     "args": ["mcp"] },
  "lightcraft":  { "command": "/Users/<you>/apps/craft/lightcraft/lightcraft-cli",   "args": ["mcp"] },
  "photocraft":  { "command": "/Users/<you>/apps/craft/photocraft/photocraft-cli",   "args": ["mcp"] },
  "soundcraft":  { "command": "/Users/<you>/apps/craft/soundcraft/soundcraft-cli",   "args": ["mcp"] },
  "vectorcraft": { "command": "/Users/<you>/apps/craft/vectorcraft/vectorcraft-cli", "args": ["mcp"] }
} }
```

**Engine gotchas:**
- **Don't build from source in the cloud sandbox.** The EffectCraft CLI alone ran more than 20 minutes without finishing. Release downloads are blocked there. The Linux VM shell (`device_bash`) can't run the macOS binaries either. The MCP route via Claude Desktop is the only practical one.
- Headless MCP renders on the CPU by default; add `--gpu` to the args for speed if the Mac allows it.
- Files have to be reachable by the engine on the Mac. Stage the inputs into a connected folder with `device_commit_files` first, point the engine at that path, then stage the results back with `device_stage_files` to check them.
- If a tool's server shows `failed` or `retrying` in `get_device_info.localMcpServers`, tell the user its state and continue with the HTML + ffmpeg pipeline.