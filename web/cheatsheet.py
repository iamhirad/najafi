"""Midterm cheat sheet (sessions 1-17): jozve/cheatsheet.md -> one A4 sheet, two sides.

python3 cheatsheet.py        -> pdf/Chit-Sheet-Miyanterm.pdf  (+ pdf/cheatsheet.html)

Each "# ..." heading starts a side. Tables before the first "## ..." on a side span the full
width; every "## ..." heading starts a box that flows through three columns. The font size of
both sides is chosen automatically (cheatfit.js) as the largest that keeps each side on one page
(capped), and any room left over becomes extra spacing on that side.
"""
import json
import os
import subprocess
import sys

from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build  # noqa: E402
import convert  # noqa: E402
import template  # noqa: E402

SRC = os.path.join(HERE, '..', 'jozve', 'cheatsheet.md')
OUT_DIR = os.path.join(HERE, 'pdf')
PDF_NAME = 'Chit-Sheet-Miyanterm.pdf'
TITLE = 'چیت‌شیت میان‌ترم آمار و احتمال مهندسی'

CSS = r"""
@page { size: A4; margin: 0; }
html, body { margin: 0; padding: 0; background: #fff; }
body { font-family: "Vazirmatn", sans-serif; color: #121826; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.side { --fs: 8pt; --sp: 1; --acc: #1C39BB; --acc-soft: #E9EDFB; --line: #CDD3E0; box-sizing: border-box;
  width: 210mm; height: 297mm; padding: 5mm 5mm 4mm; display: flex; flex-direction: column; overflow: hidden;
  break-after: page; font-size: var(--fs); line-height: calc(1.24 + .07 * var(--sp)); }
.side.s2 { --acc: #00695C; --acc-soft: #E3F3F0; --line: #C9DAD6; }
.hdr { display: flex; justify-content: space-between; align-items: baseline; gap: 3mm; border-bottom: 1.4px solid var(--acc);
  padding-bottom: .6mm; margin-bottom: calc(1.2mm * var(--sp)); font-size: 1.08em; }
.hdr b { color: var(--acc); font-weight: 800; font-size: 1.12em; }
.hdr .t { font-weight: 700; }
.hdr .m { color: #5A6273; font-size: .9em; }
.top { flex: none; }
.top table { width: 100%; border-collapse: collapse; font-size: .94em; margin: 0 0 calc(1.2mm * var(--sp)); table-layout: auto; }
.top th { background: var(--acc-soft); color: var(--acc); font-weight: 800; }
.top td, .top th { border: .4pt solid var(--line); padding: calc(.1em * var(--sp)) .35em; text-align: center; white-space: nowrap; }
.top tr:nth-child(even) td { background: #FAFBFD; }
.top td:first-child { font-weight: 700; text-align: start; }
.top td:last-child { text-align: start; color: #2E3646; }
.cols { flex: 1 1 auto; min-height: 0; column-count: 3; column-gap: 3.2mm; column-fill: auto; }
.b { break-inside: avoid; border: .5pt solid var(--line); border-radius: 3px; margin: 0 0 calc(1.3mm * var(--sp));
  padding: 0 1.3mm calc(.5mm * var(--sp)); }
.b h2 { font-size: 1.05em; font-weight: 800; color: #fff; background: var(--acc); margin: 0 -1.3mm calc(.7mm * var(--sp));
  padding: calc(.08em * var(--sp)) .6em; border-radius: 2.5px 2.5px 0 0; break-after: avoid; }
.b p { margin: 0 0 calc(.3em * var(--sp)); padding-inline-start: .8em; text-indent: -.8em; }
.b p::before { content: "▪"; color: var(--acc); display: inline-block; width: .8em; text-indent: 0; font-size: .8em; }
.b strong { font-weight: 800; color: #000; }
mjx-container[jax="SVG"] { direction: ltr; }
mjx-container[jax="SVG"] > svg { overflow: visible; }
mjx-container[jax="SVG"]:not([display]) { unicode-bidi: isolate; }
.cols mjx-container > svg { max-width: 100%; height: auto; }
.dm { display: block; text-align: center; margin: .1em 0; }
.en { direction: ltr; unicode-bidi: isolate; }
.foot { flex: none; text-align: center; color: #8A92A3; font-size: .8em; margin-top: .3mm; }
"""


def load():
    r = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html', '--mathjax', '--wrap=none', SRC],
                       capture_output=True, check=True)
    soup = BeautifulSoup(r.stdout.decode(), 'html.parser')
    for tb in soup.find_all('table'):
        for cg in tb.find_all('colgroup'):
            cg.decompose()
        for el in tb.find_all(['th', 'td', 'tr', 'col']):
            el.attrs.pop('style', None)
            el.attrs.pop('class', None)
    for sp in soup.find_all('span', class_='en'):
        sp['dir'] = 'ltr'
    # a full stop right after a formula that ends a paragraph tends to wrap onto a line of its own
    for m in soup.find_all('span', class_='math'):
        nxt = m.next_sibling
        if nxt is not None and nxt.next_sibling is None and isinstance(nxt, str) and nxt.strip() == '.':
            nxt.extract()
    sides = []
    for node in list(soup.children):
        if getattr(node, 'name', None) is None:
            continue
        if node.name == 'h1':
            sides.append({'title': node.decode_contents(), 'top': [], 'boxes': []})
        elif node.name == 'h2':
            sides[-1]['boxes'].append([node])
        elif sides[-1]['boxes']:
            sides[-1]['boxes'][-1].append(node)
        else:
            sides[-1]['top'].append(node)
    return sides


def page_html(sides, sizes=None):
    parts = []
    for i, s in enumerate(sides):
        boxes = ''.join('<section class="b">%s</section>' % ''.join(str(n) for n in box) for box in s['boxes'])
        style = (' style="--fs:%spt;--sp:%s"' % sizes[i]) if sizes else ''
        parts.append(
            '<section class="side s%d"%s><header class="hdr"><b>%s</b><span class="t">روی %s · %s</span>'
            '<span class="m">دکتر امیر نجفی · دانشگاه صنعتی شریف · جلسات ۱ تا ۱۷</span></header>'
            '<div class="top">%s</div><div class="cols">%s</div>'
            '<div class="foot">جزوه کامل و توضیح هر فرمول: iamhirad.github.io/najafi</div></section>' % (
                i + 1, style, TITLE, convert.fa(i + 1), s['title'].split(':', 1)[-1].strip(),
                ''.join(str(n) for n in s['top']), boxes))
    body = BeautifulSoup(''.join(parts), 'html.parser')
    convert.convert_digits(body)
    return ('<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><title>%s</title>%s'
            '<style>%s</style></head><body>@@DEFS@@%s</body></html>') % (TITLE, template.FONTS, CSS, str(body))


def write(html, path):
    html, defs = build.render_math(html)
    html = html.replace('@@DEFS@@', defs, 1)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(html)


def main():
    import print as pr
    os.makedirs(OUT_DIR, exist_ok=True)
    sides = load()
    html_path = os.path.join(OUT_DIR, 'cheatsheet.html')
    write(page_html(sides), html_path)
    r = subprocess.run(['node', os.path.join(HERE, 'cheatfit.js'), html_path], capture_output=True, check=True)
    fit = json.loads(r.stdout.decode().strip().splitlines()[-1])
    sizes = [(f['fs'], f['sp']) for f in fit]
    print('font size (pt) and spacing per side:', sizes)
    for i, f in enumerate(fit):
        for sh in f['shrunk']:
            print('  side %d: formula scaled to %.0f%% in: %s' % (i + 1, 100 * sh['ratio'], sh['text']))
    write(page_html(sides, sizes), html_path)
    pdf_path = os.path.join(OUT_DIR, PDF_NAME)
    pr.render_pdf(html_path, pdf_path)
    from pypdf import PdfReader
    n = len(PdfReader(pdf_path).pages)
    print('wrote', pdf_path, '(%d pages)' % n)
    if n != len(sides):
        print('warning: expected %d pages' % len(sides))


if __name__ == '__main__':
    main()
