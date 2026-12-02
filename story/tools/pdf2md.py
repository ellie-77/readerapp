#!/usr/bin/env python3
"""Rebuild a finalized "Read My Lips" chapter PDF into repo Markdown.

usage: python3 story/tools/pdf2md.py Read_My_Lips_Chp03.pdf story/chapters/chapter-03.md
needs: pip install pymupdf   (run it from a venv; macOS has no pdftotext here)

The PDFs are built by the read-my-lips-pdf skill (Noto Naskh, shaped glyphs). Their text
layer is messy: words come out in visual order, dotted letters are stored as zero-width
marks with the letter body hidden in a fake space, dots can land on their own "line",
digits are reversed and scene separators are drawn as graphics. This script undoes all
of that, then:
  * rebuilds paragraphs from ragged line ends, dates, titles and ⁂ separators (from gaps),
  * repairs letters the PDF dropped (mostly «ت»/«ی») against the vocabulary of the repo,
  * swaps the reader names back to the repo names (جیسونگ→سه‌هان …).
Always read the printed REVIEW list and the git diff afterwards: a dropped letter that
still forms a real word (e.g. «گوشش» for «گوشیش») cannot be caught automatically.
"""
import collections, glob, os, re, statistics, sys, unicodedata
import pymupdf

SRC, OUT = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # story/
READER_TO_REPO = [('جیسونگ', 'سه‌هان'), ('مینهو', 'جونهو'), ('فلیکس', 'سانگ‌وو'), ('هیونجین', 'هیون‌سو'),
                  ('دوری', 'موری'), ('سونی', 'دونی'), ('دونگی', 'سوری')]
ADV = 'اصل حتم ظاهر واقع تقریب مثل معمول احتمال کامل دقیق فعل اتفاق نسبت قطع تمام عمد بعد'.split()


def page_rows(page):
    cs = []
    for b in page.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            for sp in l['spans']:
                for c in sp['chars']:
                    x0, y0, x1, y1 = c['bbox']
                    cs.append(((y0 + y1) / 2, x0, x1, unicodedata.normalize('NFKC', c['c'])))
    cs.sort()
    rows = []
    for c in cs:
        if rows and abs(rows[-1][0] - c[0]) < 3: rows[-1][1].append(c)
        else: rows.append([c[0], [c]])
    stray = lambda r: all(abs(c[2] - c[1]) < 0.05 or not c[3].strip() for c in r[1])
    main = [r for r in rows if not stray(r)]
    for r in rows:                                   # dots/zero-width marks on their own row → nearest real line
        if stray(r) and main:
            m = min(main, key=lambda m: abs(m[0] - r[0]))
            if abs(m[0] - r[0]) < 14: m[1].extend(r[1]); r[1] = []
    out = []
    for y, chars in sorted([r for r in rows if r[1]], key=lambda r: r[0]):
        zero = [c[1] for c in chars if c[3].strip() and abs(c[2] - c[1]) < 0.05]
        keep = [c for c in chars if not (c[3] == ' ' and any(abs(z - c[1]) < 0.06 or abs(z - c[2]) < 0.06 for z in zero))]
        keep.sort(key=lambda c: -((c[1] + c[2]) / 2))
        txt = re.sub(r' +', ' ', ''.join(c[3] for c in keep)).strip()
        txt = re.sub(r'[0-9۰-۹]+', lambda m: m.group()[::-1], txt)
        out.append((y, min((c[1] for c in keep if c[3].strip()), default=0), txt))
    return out


doc = pymupdf.open(SRC)
paras, cur = [], []
def flush():
    global cur
    if cur: paras.append(' '.join(cur)); cur = []
done = False
for page in list(doc)[2:]:                           # skip cover + info page
    rows = [(y, mx, t) for y, mx, t in page_rows(page)
            if t and 'daeR' not in t and 'yB' not in t and not re.fullmatch(r'[0-9]+', t)]
    gaps = [b[0] - a[0] for a, b in zip(rows, rows[1:])]
    pitch = statistics.median(gaps) if gaps else 20
    prev = None
    for y, mx, t in rows:
        if t.startswith('پایان فصل'): flush(); paras.append(t); done = True; break
        if prev is not None and y - prev > pitch * 1.7: flush(); paras.append('⁂')
        prev = y
        if re.match(r'^فصل [۰-۹0-9]+:', t): flush(); paras.append('# ' + t); continue
        if re.match(r'^\S*شنبه، [۰-۹]+ \S+ [۰-۹]{4}$|^جمعه، ', t): flush(); paras.append('*' + t + '*'); continue
        cur.append(t)
        if mx > 100: flush()                         # ragged (short) line = paragraph end
    if done: break
flush()
out = []
for p in paras:
    if p == '⁂' and (not out or out[-1] == '⁂' or out[-1].startswith('#')): continue
    out.append(p)
txt = '\n\n'.join(out) + '\n'

# ---- repair dropped letters against the repo's own vocabulary ----
corpus = ''.join(open(f, encoding='utf-8').read() for f in glob.glob(ROOT + '/chapters/*.md') + glob.glob(ROOT + '/docs/*.md'))
corpus += ' ' + ' '.join(a for a, _ in READER_TO_REPO)
W = re.compile(r'[؀-ۿ‌]+')
vocab = collections.Counter(W.findall(corpus))
txt = re.sub(r'([؀-ۿ]*)ً([؀-ۿ]*)',
             lambda m: m.group(1) + 'اً' + (' ' if m.group(2) else '') + m.group(2) if m.group(1) in ADV else m.group(1) + m.group(2), txt)
def merge(m):
    a, b = m.group(1), m.group(2)
    if a in vocab and b in vocab: return m.group(0)
    for ch in ('ی', 'ت', ''):
        if vocab[a + ch + b] >= 2: return a + ch + b
    return m.group(0)
txt = re.sub(r'([؀-ۿ‌]+) ([؀-ۿ‌]+)', merge, txt)
review = []
def tokfix(m):
    w = m.group(0)
    if w in vocab: return w
    cands = [w[:i] + ch + w[i:] for i in range(len(w) + 1) for ch in 'تی' if (w[:i] + ch + w[i:]) in vocab]
    ctx = txt[max(0, m.start() - 30):m.end() + 20].replace('\n', ' / ')
    if cands:
        best = max(cands, key=lambda x: vocab[x]); review.append(f'FIXED {w}→{best} :: {ctx}'); return best
    review.append(f'UNKNOWN {w} :: {ctx}'); return w
txt = W.sub(tokfix, txt)
txt = re.sub(r' +([.،:؛!؟»)])', r'\1', txt)
txt = re.sub(r'([«(]) +', r'\1', txt)
for a, b in READER_TO_REPO: txt = txt.replace(a, b)
open(OUT, 'w', encoding='utf-8').write(txt)
print(f'wrote {OUT}: {len(txt.split())} words, {txt.count(chr(10) * 2)} paragraphs')
print('REVIEW (check each in context; many UNKNOWN are just new words):')
print('\n'.join(review))
