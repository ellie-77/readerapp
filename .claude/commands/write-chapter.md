Write or revise Chapter $ARGUMENTS based on our core story documents.

Steps:
1. Read `story/docs/story-bible.md` and `story/docs/handoff-state.md` carefully. In the handoff, read the section «درس‌های ویرایش نهایی کاربر روی فصل ۱ و ۲» first: it is the user's own edit of chapters 1–2 turned into rules, and it overrides every other style note.
2. Read `story/chapters/chapter-01.md` and `story/chapters/chapter-02.md` (the user's finalized, published versions) as the style reference, then read the previous chapter to match tone and continuity. Where an older draft chapter (3 onward) sounds different from chapters 1–2, follow chapters 1–2.
3. Draft Chapter $ARGUMENTS according to the planned events in the story bible and the latest context in the handoff notes.
4. Before saving, run the checklist from that handoff section (item 15) on the draft, and fix it in place:
   - count «انگار» (aim ≤ 5–6) and «مثل»; remove interpretation added after an action;
   - no semicolons; about 4–5 commas per 100 words; break long «و» chains into short sentences;
   - every dialogue tag goes before the quote («جونهو گفت: «…»») — never «"…" گفت.»;
   - write the small physical and time bridges (where people are, what is in their hands, how much time passed);
   - turn any wise or aphoristic line one notch more ordinary; cut narrator reflections that explain a feeling;
   - user spellings: «می‌اومد»، «وایمی‌ستاد»، «یکیشون»، «چی‌کار»، «زندگی‌ش».
   Tools: `python3 story/tools/stylefix.py <chapter>` does the mechanical part (tags before quotes, «، و», «؛», spellings); then read every sentence it split. `python3 story/tools/stylecheck.py <chapter>` prints the numbers and the lines still to fix.
   Also keep a thread under the small acts: each chapter should carry at least one open question or secret across scenes (for now the complaint ladder, ch. 3–7), and end on a small forward hook.
5. Save the output to `story/chapters/chapter-$ARGUMENTS.md` (use two-digit zero-padded numbers for the filename, e.g., `chapter-01.md`).
6. Summarize what you wrote and ask me for feedback, plot adjustments, or character edits.

Do not modify `story/docs/story-bible.md` or `story/docs/handoff-state.md` as part of this command. Those files are only updated via the `/sync-state` command or an explicit request.
