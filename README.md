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

Version **1.2.0**: the Latin letters were redrawn, with open counters and kerning. Live specimen with editable text: [`specimen.html`](specimen.html).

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

### Extended commercial license — $45 one-time

Need Frimet **without the credit line**, for example in a logo, on packaging or in an app? The extended license removes the credit condition, one-time, no royalties. It also adds **Frimet Text**, three Hebrew text weights. Price: **$45**.

**[Buy the extended license](https://frimet-font.vercel.app/en/)** — you get the download link right after payment.

## Support

Frimet is free with credit, and stays that way. If it saved your headlines from template-land, you can support future weights, niqqud and accented Latin via GitHub Sponsors (once enabled on this account) — or simply star the repo and share it with a designer.

## Frimet Design

Frimet is designed by **Gilad Frimet / Frimet Design** — website design and branding with a human hand, in Hebrew and English. For projects: **[frimet@gmail.com](mailto:frimet@gmail.com)**

## Building from source

The Latin letters and their kerning are built by [`build/build_latin.py`](build/build_latin.py), which redraws them in the font files in `dist` and leaves the Hebrew untouched:

```
python build/build_latin.py dist out
```

Requires Python with `fonttools`, `brotli`, `shapely`.

---

Designed by **Gilad Frimet / Frimet Design** · Originally made for mazati.co.il, released to the public in December 2026.
