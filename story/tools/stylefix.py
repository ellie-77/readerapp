#!/usr/bin/env python3
"""Mechanical part of the user's edit style (see handoff «درس‌های ویرایش نهایی کاربر»).
usage: python3 story/tools/stylefix.py chapter.md
  * «…» X گفت.      → X گفت: «…»      (and merges a quote that directly follows)
  * «…» X گفت، و …  → X گفت: «…» و …
  * «، و»           → « و» in short clauses, or a new sentence after a long clause
  * «؛»             → «.»
  * spellings       میومد → می‌اومد …
Everything else (انگار، تفسیر بعد از کار، پل‌ها) still needs a human pass; run stylecheck.py after.
"""
import re, sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
M = '\u0001'
TAG = re.compile(r'«([^«»\n]+)»[  ]*((?:[^\s«».،:؛]+ ){0,3}?)(گفت|پرسید)([.،])')
def tag(m):
    q, who, verb, punct = m.groups()
    return f'{who}{verb}: «{q}»{M}' + ('' if punct == '.' else '')
s = TAG.sub(tag, s)
s = s.replace('»' + M + ' «', ' ')        # «a» «b» right after a moved tag → one quote «a b»
s = s.replace(M, '')
def comma_and(m):
    start = max(s.rfind('.', 0, m.start()), s.rfind('\n', 0, m.start()), s.rfind('؟', 0, m.start()), s.rfind('!', 0, m.start()), s.rfind('«', 0, m.start()))
    return '. ' if len(s[start + 1:m.start()].split()) > 12 else ' و '
s = re.sub(r'، و ', comma_and, s)
s = s.replace('؛', '.')
for a, b in [('نمیومد', 'نمی‌اومد'), ('میومد', 'می‌اومد'), ('وایمیستاد', 'وایمی‌ستاد'), ('وایمیستن', 'وایمی‌ستن'), ('چیکار', 'چی‌کار'), ('یکی‌شون', 'یکیشون')]:
    s = s.replace(a, b)
s = re.sub(r'\.\s*\.', '.', s)
open(p, 'w', encoding='utf-8').write(s)
print('fixed', p)
