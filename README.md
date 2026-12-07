# Néféli Mavrogonatos – Online Resume

Personal resume website, hosted with GitHub Pages.

**Live site:** https://nefeli-mavrogonatos.github.io/resume/

## What's in this repo

| Path | Purpose |
| --- | --- |
| `index.html` | The whole site: one self-contained page (HTML, CSS and a little JavaScript). |
| `resume.pdf` | A4 version (2 pages), served by the **Download** button on the site. |
| `badges/` | Certification badges (scrolling strip) and the Trailhead icon (`trailhead.webp` for the site, `trailhead-dark.webp` for the PDF). |
| `favicon.*`, `apple-touch-icon.png` | Site icons. |
| `tools/make_pdf.py` | Regenerates `resume.pdf` from `index.html`. |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are. |

## Design

- Fonts: Bebas Neue (headings) and Open Sans (body), loaded from Google Fonts.
- Palette: Salesforce blue, white background.
- The PDF is produced from the same page using its `@media print` styles, so the web page and the PDF stay in sync.

## Updating the resume

1. Edit `index.html` (content and style live in the same file).
2. If anything visible changed, regenerate the PDF:
   ```bash
   pip install playwright && playwright install chromium
   python3 tools/make_pdf.py
   ```
   Check that it is still 2 pages.
3. Commit and push to `main`. GitHub Pages redeploys in about a minute.
4. Hard-refresh the site (Cmd+Shift+R) to bypass the browser cache.

Keep these in step whenever something changes: the certification list and its badges, the Education section, and the PDF.

## Hosting

GitHub Pages, deployed from the `main` branch, root folder (Settings → Pages).

## Copyright

© Néféli Mavrogonatos. All rights reserved. The content, text and design may not be reused or redistributed without permission.
