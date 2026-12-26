Majors: 2. Minors: 5.

# W38 cold self-review: The ReThink of Thinking, living edition 4 (26 Dec 2026)

Reviewer: the same Claude session that drafted the edition 4 additions, re-reading cold against the W38 brief. A self-check, not an independent review.

## Majors (all fixed)
1. **Invented citation detail.** The first draft of note N57 gave full first names for the authors of "Correlated errors in large language models" that do not appear in the white paper's reference. Replaced with the initials it gives (E. M. Kim, A. Garg, K. Peng, N. Garg).
2. **Pen-name rule, new artifact.** companion/book.json would have carried note C6 (A. Zoic, *Godspawn* notes) in a machine-readable file credited to rick Ballard. Omitted from the companion only.

## Minors
- Fixed: the WP10 retelling said someone other than rick would "do the scoring"; the paper says the analysis team must have no stake in the result. Now matches.
- Fixed: chapter 9's [Question] on category theory is now partly answered by the WP02 retelling, and the text says so.
- **Steward decision, not changed:** chapter 10 ("The five gates, from a story") and note C6 cite *Godspawn*, by A. Zoic, including unpublished successor-part notes, in a book by rick Ballard. It names no identity link, but it is the closest thing to one in these four books. Consider citing the published novel only, or keeping the gates without the citation detail.
- Not fixed: N51 to N57 are cited as the white papers cite them and were not rechecked against the originals; each note says so.
- Not fixed (release gate): the white papers are draft 0.1 for the steward's revision; the retellings may need updating once he revises them.

## Checks
- Book-specific: plain retellings of WP02 "Rendered Mathematics" (chapter 9, new section after "Relations before things") and WP10 "From Serial Science to CoScience" (chapter 11, after "For research groups"). Both carry their status: drafts, no data, hypotheses with falsifiers. Sources C10, C11, N51 to N57 added. New glossary entries: CoScience, non-flat primitive.
- Brief items: reading paths; skip-if lines (chapter 5, the new chapter 9 section, Appendices A to E, F); Appendix F Living sources (7 posts, all CITE; 4 sister repos); archive links on every linked note; companion files; "Reviewed and read by" in Appendix D.
- Readability (front door and chapters 1 to 12): before avg 14.5, 3.8% over 35 (39 of 1021); after avg 14.4, 3.6% (39 of 1092).
- Build: workflow pandoc line (--split-level=1) with cobook.css and cobook.lua. EPUBCheck 5.1.0: 0 fatals, 0 errors, 0 warnings.
