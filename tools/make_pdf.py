"""Regenerate resume.pdf from index.html (uses the page's own @media print styles).

Usage:  python3 tools/make_pdf.py [scale]      (default scale 0.62, keeps it to 2 A4 pages)
Needs:  pip install playwright && playwright install chromium   (and internet access for Google Fonts)
"""
import sys, pathlib, tempfile, shutil
from playwright.sync_api import sync_playwright

root = pathlib.Path(__file__).resolve().parent.parent
scale = float(sys.argv[1]) if len(sys.argv) > 1 else 0.62

# The PDF uses a dark-blue Trailhead icon (the web version is white, for the blue contact band).
tmp = pathlib.Path(tempfile.mkdtemp())
shutil.copytree(root / "badges", tmp / "badges")
html = (root / "index.html").read_text().replace("badges/trailhead.webp", "badges/trailhead-dark.webp")
(tmp / "index.html").write_text(html)

footer = ('<div style="width:100%;font-size:9px;font-family:Open Sans,Helvetica,Arial,sans-serif;'
          'font-weight:300;color:#9aa4ab;text-align:right;padding-right:20.5mm;">'
          '<span class="pageNumber"></span>/<span class="totalPages"></span></div>')

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto((tmp / "index.html").as_uri())
    pg.wait_for_load_state("networkidle")
    pg.pdf(path=str(root / "resume.pdf"), format="A4", print_background=True, scale=scale,
           margin=dict(top="11mm", bottom="11mm", left="8mm", right="8mm"),
           display_header_footer=True, header_template="<span></span>", footer_template=footer)
    b.close()
shutil.rmtree(tmp)
print("Wrote", root / "resume.pdf")
