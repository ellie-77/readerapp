Synchronize our core story documents with the final version of the latest chapter and all edits discussed in this session.

Steps:
1. Read the latest chapter file in `story/chapters/` and review all plot, character, and timeline adjustments we made during this session.
   - If the user has given a finalized chapter PDF (`story/pdfs/Read_My_Lips_ChpNN.pdf`), that PDF is the source of truth. Rebuild the Markdown with `python3 story/tools/pdf2md.py <pdf> story/chapters/chapter-NN.md` (needs `pymupdf`, install it in a scratch venv), check every line of its REVIEW output and the `git diff` by hand, and fix any letter the PDF dropped.
   - Then compare the user's final text with the previous draft and add any new editing pattern to the handoff section «درس‌های ویرایش نهایی کاربر» (with a bad → good example), so the next chapter is written that way from the start.
2. Update `story/docs/story-bible.md` to reflect any changes to character traits, relationships, lore, or future chapter outlines caused by our edits.
3. Update `story/docs/handoff-state.md` with a concise summary of the newly completed chapter, the current status of the characters, unresolved hooks, and essential handoff context needed before writing the next chapter.
4. Update and republish the story-map artifact (https://claude.ai/artifact/4XQkBeqvkkLmqwDju4t4wx). The map uses the reader names (جیسونگ، مینهو، فلیکس، هیونجین؛ cats دوری، سونی، دونگی), not the doc names.
5. Show me a summary of the exact changes you made to both documentation files so I can review them with `git diff`.
