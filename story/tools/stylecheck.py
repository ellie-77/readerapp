#!/usr/bin/env python3
"""Check a chapter against the user's final-edit rules (handoff: «درس‌های ویرایش نهایی کاربر»).

usage: python3 story/tools/stylecheck.py story/chapters/chapter-05.md [--fix-spelling]
Prints the numbers next to the targets taken from the user's own chapters 1–2, then every line
that needs a look. --fix-spelling only applies the safe spelling swaps (میومد → می‌اومد …).
"""
import re, sys

path = sys.argv[1]
text = open(path, encoding='utf-8').read()
SPELL = [('نمیومد', 'نمی‌اومد'), ('میومد', 'می‌اومد'), ('وایمیستاد', 'وایمی‌ستاد'), ('وایمیستن', 'وایمی‌ستن'),
         ('وایمیسته', 'وایمی‌سته'), ('چیکار', 'چی‌کار'), ('یکی‌شون', 'یکیشون')]
if '--fix-spelling' in sys.argv:
    for a, b in SPELL: text = text.replace(a, b)
    open(path, 'w', encoding='utf-8').write(text)

body = re.sub(r'^#.*$|^\*.*\*$', '', text, flags=re.M)
words = len(body.split())
sents = [s for s in re.split(r'[.!?؟…]+', body) if s.strip()]
n = lambda pat: len(re.findall(pat, body))
print(f'{path}: {words} words')
print(f'  «انگار»     {n("انگار"):3}   (target ≤ 6)')
print(f'  «مثل »      {n(r"مثل "):3}   (keep few; ~3 crafted images per chapter)')
print(f'  semicolons  {body.count("؛"):3}   (target ~0)')
print(f'  commas/100  {100 * body.count("،") / max(words, 1):5.1f} (target 4–5)')
print(f'  words/sent  {words / max(len(sents), 1):5.1f} (target ~9)')
TAG_AFTER = r'»\s*(?:[^\s«»]+\s){0,3}?(?:گفت|پرسید|جواب داد)[.،]'
print(f'  tag after quote {n(TAG_AFTER):3} (target 0: write «X گفت: «…»»)')
print('\nLines to look at:')
for i, line in enumerate(text.split('\n'), 1):
    hits = []
    if re.search(TAG_AFTER, line): hits.append('tag-after')
    if 'انگار' in line: hits.append('انگار')
    if '؛' in line: hits.append('؛')
    for a, _ in SPELL:
        if a in line: hits.append(f'spelling:{a}')
    if hits: print(f'  {i:4} [{", ".join(hits)}] {line[:110]}')
