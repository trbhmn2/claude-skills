# Claude skills

Skills I've built for [Claude](https://claude.ai) (claude.ai and Claude Code). Each folder in `skills/` has a `SKILL.md` that tells Claude when and how to use it.

| Skill | What it does |
|---|---|
| [ask-council](skills/ask-council) | Convenes a council of advisors with deliberately different lenses who answer independently, critique each other anonymously, and are synthesised into one verdict. |
| [cine-director](skills/cine-director) | Directs cinematic AI videos: shot sizes, lenses, angles, lighting and camera moves, written up as multi-cut video-generation prompts. |
| [concisely](skills/concisely) | Concise technical answers (about 4 sentences), with jargon defined inline. |
| [exam-predictor](skills/exam-predictor) | Writes realistic mock exam papers from a course's past papers, problem sheets and lecture notes: a questions PDF plus one with fully worked solutions. |
| [math-explain](skills/math-explain) | Explains a derivation in two parts: a plain-English narration made to be read aloud by text-to-speech, then the formal equations. |
| [strokecity-insta-post](skills/strokecity-insta-post) | On-brand Instagram posts, Reels and carousels for a Sunday-league football club, in an editorial full-bleed style. |
| [video-ref-prep](skills/video-ref-prep) | Turns a messy photo or screenshot into a clean reference / first-frame image for AI image-to-video generators. |

## Using one

- **Claude Code:** copy a skill folder into `~/.claude/skills/`.
- **claude.ai:** zip a skill folder and upload it under Settings → Capabilities → Skills.

Some skills drive local apps (PhotoCraft, FilmCraft, etc.) and mention paths from my own machine; adjust those to your setup. Example photos and eval images are left out because they show real people.
