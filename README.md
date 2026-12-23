# Frimet — a free Hebrew & Latin display typeface (credit required)

**An original display typeface built to break the generic AI look.**

![Frimet Bold](images/specimen-bold.png)
![Frimet Regular](images/specimen-regular.png)

> מצאתי לי — Frimet 2026

## The story

Every website today looks the same: the same template, the same clean characterless font, the same headlines that look machine-generated. When I built [mazati.co.il](https://www.mazati.co.il), I wanted headlines with a human hand — so I drew my own typeface.

Every letter in Frimet is a hand-drawn skeleton swept with a virtual broad nib (a superellipse rotated 54°), like a calligrapher with a flat pen. No outline was taken from any existing font. The result: Hebrew and Latin letters with living contrast, soft corners, and a presence nobody will mistake for "another template".

## Download

| Weight | Install | Web |
|---|---|---|
| **Bold 700** — the original | [Frimet-Bold.ttf](dist/Frimet-Bold.ttf) | [Frimet-Bold.woff2](dist/Frimet-Bold.woff2) |
| **Regular 400** | [Frimet-Regular.ttf](dist/Frimet-Regular.ttf) | [Frimet-Regular.woff2](dist/Frimet-Regular.woff2) |

Version **1.1.0**. Live specimen with editable text: [`specimen.html`](specimen.html).

## Use on a website

```css
@font-face {
  font-family: 'Frimet';
  src: url('Frimet-Bold.woff2') format('woff2');
  font-weight: 700;
  font-display: swap;
}
@font-face {
  font-family: 'Frimet';
  src: url('Frimet-Regular.woff2') format('woff2');
  font-weight: 400;
  font-display: swap;
}
h1, h2 { font-family: 'Frimet', sans-serif; }
```

## Character coverage

120 characters: full Hebrew including final forms, Latin A–Z a–z, digits, ₪, punctuation and symbols (; & @ % $ * = _ —).
No Hebrew niqqud (vowel points) or accented Latin (é, ü) yet — planned for a future release.

## License — free with credit

Frimet is **free for personal and commercial use**, with one condition: visible credit in every public use.

> Typeface: Frimet by Gilad Frimet / Frimet Design

You may not sell the font itself, and you may not distribute modified versions under the name Frimet. Full terms: [LICENSE.md](LICENSE.md).

## Building from source

Full source is in this repo: [`build/build_original.py`](build/build_original.py) (original Hebrew skeletons) and [`build/build_extended.py`](build/build_extended.py) (Latin + two weights). Requires Python with `fonttools`, `brotli`, `shapely`.

---

Designed by **Gilad Frimet / Frimet Design** · Originally made for mazati.co.il, released to the public in December 2026.
