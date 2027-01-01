# Néféli Mavrogonatos – Online Resume

Personal resume website, hosted with GitHub Pages.

**Live site:** https://nefeli-mavrogonatos.github.io/resume/

## What's in this repo

| Path | Purpose |
| --- | --- |
| `index.html` | The whole site: one self-contained page (HTML, CSS and a little JavaScript). |
| `resume.pdf` | A4 version (1 page), served by the **Download** button on the site. |
| `badges/` | Certification badges (scrolling strip). |
| `favicon.*`, `apple-touch-icon.png` | Site icons. |
| `tools/make_pdf.py` | Builds `resume.pdf` from the content of `index.html`. |
| `tools/pdf.css` | Layout of the PDF only (not used by the website). |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are. |

## Design

- Fonts: Bebas Neue (headings) and Open Sans (body), loaded from Google Fonts.
- Palette: Salesforce blue, white background. The Claude certification uses the orange of its badge (`#d87756`).
- The PDF has its own one-page layout (`tools/pdf.css`) but takes all its text from `index.html`, so the web page and the PDF always say the same thing.
- No line ends on a single letter: write `I&nbsp;am`, `a&nbsp;project` in `index.html`.
- Dates use three-letter months (e.g. `Sep 2024 - Jul 2025`).

## Updating the resume

1. Edit `index.html` (content and style live in the same file). To change only how the PDF looks, edit `tools/pdf.css`.
2. If anything visible changed, regenerate the PDF:
   ```bash
   pip install playwright && playwright install chromium
   python3 tools/make_pdf.py
   ```
   The script stops with a message if the content no longer fits on one page.
3. Commit and push to `main`. GitHub Pages redeploys in about a minute.
4. Hard-refresh the site (Cmd+Shift+R) to bypass the browser cache.

Keep these in step whenever something changes: the certification list and its badges, the Education section, and the PDF.

## Hosting

GitHub Pages, deployed from the `main` branch, root folder (Settings → Pages).

## Copyright

© Néféli Mavrogonatos. All rights reserved. The content, text and design may not be reused or redistributed without permission.
