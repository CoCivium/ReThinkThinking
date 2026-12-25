# REVIEW_G1: ReThinkThinking glossary pass

Reviewer: independent cold review, 25 December 2026.

**Majors: 0.**

## Findings
- Coverage: complete. "receipt" (an atlas variant of CoReceipt) is used once as a plain word; no entry needed.
- Definitions match the book and the atlas. IA = Intelligent Alien, with the "intelligent agency" reading pointed to Appendix A (which does say so). CoLaws = working rules that know they are local, testable and temporary (steward wording). H-1, art phase, CoSeed, Synthkind fit their uses (CoSeed and Synthkind appear in source and book titles).
- The CoTerm entry defines a word used only in the glossary's closing line ("All CoTerms..."). Acceptable.
- First-use note: one clause in Credits (IA, see Appendix A). Accurate; Appendix A has the fuller IA note.
- Note for steward (pre-existing body text, not changed): Ch. 9 says CoCivium "is drafting a set of 'laws'". That conflicts with the settled CoLaws wording. The glossary is correct; the body sentence needs the steward's decision.
- Privacy: clean. Diff: Credits clause, one IA line reworded, nine glossary lines added, closing link line.
- Build: OK. Nav: Appendix B "Plain twins: a short glossary" between A and C; render OK.

## Method
- Pre-glossary state rebuilt as src/<Repo> overlaid with restructure/<Repo> (CognocartaConsenti: the three files the restructure renamed were dropped). Full diff against the merged copy; gloss and gloss_out compared byte for byte.
- Coverage by script: every atlas term and variant (coterm_atlas_r0.json, terms + long_tail), every Co[A-Z] coinage and every "+" coinage in the reader-facing text (glossary excluded, URLs excluded), checked against the glossary entries; companion terms also checked case-insensitively and read in context.
- Definitions read against the book's own uses and the atlas; steward-settled meanings checked (IA = Intelligent Alien; OE; CoLaws never "laws").
- Privacy: added text scanned for emails and two-word proper names.
- Build: tools/build.py, then pandoc with the workflow flags plus kit cobook.css and cobook.lua; nav read and every nav link resolved; glossary page rendered with kit/render.py.

## After reading GLOSS_CHANGES.md
- Its account matches what was found here. No new issues.
