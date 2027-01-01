"""Build resume.pdf (one A4 page) from the content of index.html.

The text always comes from index.html; only the layout (tools/pdf.css) is specific to the PDF.

Usage:  python3 tools/make_pdf.py [output.pdf]      (default: resume.pdf)
Needs:  pip install playwright && playwright install chromium   (and internet access for Google Fonts)
        Set CHROMIUM_PATH to use a browser that is already installed.
"""
import os
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ("https://fonts.googleapis.com/css2?family=Bebas+Neue"
         "&family=Open+Sans:ital,wght@0,400;0,500;0,700;1,400;1,500;1,700&display=swap")

# Reads the page content and returns the HTML body of the PDF.
BUILD = r"""() => {
  const q = s => document.querySelector(s), all = (s, e = document) => [...e.querySelectorAll(s)];
  const html = s => q(s).outerHTML;

  // The PDF shows contact details without labels or icons; visa has its own section.
  q('.ct .vsc').remove();
  all('.ct dt, .ct svg').forEach(e => e.remove());
  q('.prof').innerHTML = q('.prof').innerHTML.replace(/go-live/g, '<span class="nb">go-live</span>');

  const roles = q('.hero .role').textContent.split(' | ').map(r => `<span>${r}</span>`).join('');
  const card = a => `<article class="card ${a.classList.contains('cur') ? 'cur' : ''}"><div class="hd">
    ${a.querySelector('h4').outerHTML}${a.querySelector('.d').outerHTML}</div>${a.querySelector('ul').outerHTML}</article>`;
  const timeline = all('#experience .co, #experience .break').map(e => e.matches('.break') ? e.outerHTML
    : `<div class="co">${e.querySelector('h3').outerHTML}${all('article', e).map(card).join('')}</div>`).join('');
  const cert = l => `<li class="${l.closest('.sub') ? 'sub' : ''} ${l.classList.contains('claude') ? 'claude' : ''}">
    ${l.textContent.replace('Marketing Cloud Engagement', 'Marketing Cloud<br>Engagement')}</li>`;
  const certs = all('.certs > .card').map(c => `<div><h3>${c.querySelector('h3').innerHTML}</h3>
    <ul>${all('li:not(.grp), .t', c).map(cert).join('')}</ul></div>`).join('');

  return `<div id="page"><aside>
    <h1>${q('h1').textContent.replace(' ', '<br>')}</h1><p class="role">${roles}</p>${html('.hero .vs')}<br>${html('.ov')}
    <section><h2>Contact</h2>${html('.ct')}</section>
    <section><h2>Education</h2>${all('.er').map(e => e.outerHTML).join('')}</section>
    <section><h2>Certifications</h2><div class="certs">${certs}</div></section>
    <section><h2>Visa status</h2><div class="visa">${q('.vs2').innerHTML}</div></section>
  </aside><main>
    <section><h2>Profile</h2>${html('.prof')}</section>
    <section><h2>Work Experience</h2><div class="tl">${timeline}</div></section>
  </main></div>`;
}"""

# Lowest point of each column, in mm (the page is 297 mm high).
BOTTOM = """() => ['aside', 'main'].map(c =>
  Math.max(...[...document.querySelectorAll(c + ' *')].map(e => e.getBoundingClientRect().bottom)) * 25.4 / 96)"""


def main():
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "resume.pdf"
    css = (ROOT / "tools" / "pdf.css").read_text(encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        page = browser.new_page()
        page.emulate_media(media="print")
        page.goto((ROOT / "index.html").as_uri())
        title, body = page.title(), page.evaluate(BUILD)
        page.set_content(f'<html lang="en"><head><title>{title}</title><link href="{FONTS}" rel="stylesheet">'
                         f"<style>{css}</style></head><body>{body}</body></html>", wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        left, right = page.evaluate(BOTTOM)
        if max(left, right) > 288:
            sys.exit(f"Too long for one page (left column ends at {left:.0f} mm, right at {right:.0f} mm, "
                     "limit 288 mm). Shorten the text or tighten tools/pdf.css.")
        page.pdf(path=str(out), print_background=True, prefer_css_page_size=True)
        browser.close()
    print(f"Wrote {out} (columns end at {left:.0f} mm and {right:.0f} mm of 297 mm)")


if __name__ == "__main__":
    main()
