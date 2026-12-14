# Thinking — The Product Photo Prompt Formula

## The entry

A fill-in template plus one filled example (a matte sage ceramic mug),
722 characters and 95 words — under both the 780-character gate and the
120-word limit.

## Design choices

- **Only three slots.** `[PRODUCT]`, `[MATERIAL/COLOR/KEY DETAIL]`, and
  `[BACKGROUND: pure white/pastel]` are the only things a seller should
  have to think about. Everything else is a locked default, so two
  different products shot with the formula look like one catalog.
- **Every photographic decision is pinned, not suggested.** Angle
  (45° three-quarter hero), lens and aperture (85mm, f/8 — flat,
  distortion-free, sharp front to back), framing (square 1:1, product
  fills 80% of frame), and a three-point lighting recipe a model can
  actually render: large softbox key upper-left, white fill card right,
  thin rim light behind to separate the product from the backdrop.
- **The grounding details sell "studio".** A seamless backdrop alone
  makes products float; the soft contact shadow and faint reflection
  are what anchor the object to a surface. True-to-life color matters
  commercially — a pretty but wrong-colored product photo causes
  returns.
- **A negative prompt is part of the formula.** Hands, text, logos,
  watermarks, props, distortion, and blur are the usual failure modes
  of AI product shots, so they are banned in the template itself rather
  than left for each user to rediscover.
- **Square framing was added on revision.** The first draft said only
  "centered", which lets a model return any aspect ratio and any amount
  of dead space. Locking square 1:1 with the product filling 80% of
  the frame matches how marketplace listings actually display, and it
  cost only seven words.
- **The example proves the slots, briefly.** The mug example repeats
  only the load-bearing settings instead of copying the whole template,
  which keeps the total under 120 words while showing exactly how the
  blanks get filled.

## Alternatives rejected

- **A longer, more "professional" prompt** with ISO, shutter speed, and
  color temperature: image models largely ignore EXIF-style numbers,
  and the words were better spent on visible things (shadow, rim
  light, framing).
- **Lifestyle/context styling** (props, hands holding the product,
  kitchen counter): prettier, but it fights the brief — a reusable
  studio formula for any small product — and props are exactly what
  makes AI renders go wrong.
- **More slots** (mood, season, surface): each extra blank makes the
  formula less copy-pasteable and the catalog less consistent. Three
  slots is the sweet spot.

## Gate compliance

`main.py` is deterministic and writes the formula plus a trailing
newline to `/output/entry.txt` as UTF-8: 722 characters (723 with the
newline), 95 words, inside the 1–780 character gate and the
under-120-words rule.
