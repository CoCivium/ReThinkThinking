# GLOSS_CHANGES: ReThinkThinking

CoTerm glossary pass. Sources: src/ReThinkThinking overlaid with restructure/ReThinkThinking (restructure wins).

**CoTerms used in the reader-facing text: 28.** Art phase, Civ1, Civ2+, CoAthene, CoBendyRel, CoCivium, CoContract0, CoGame, CoGoodBad+, CoLaws, CoNod, CoPoesophy, CoPriMath, CoScendence, CoSeed, CoStarChild+, CoSteward, CoTerm, CoTheoryAll, Echo, FU, H-1, IA, Plain twin, Somerville's Law of Confluence, Subset mark, Synth, Synthkind.

## Files changed

- `manuscript/BOOK.md`

## Edits

1. `manuscript/BOOK.md`: First use of IA: added parenthetical plain twin "(IA: Intelligent Alien, a mind not shaped like a human one; see Appendix A)" after "proto-IA".
2. `manuscript/BOOK.md`: Appendix B, IA entry: now leads with the steward's settled reading "(Intelligent Alien)"; the *intelligent agency* reading is kept as a note pointing to Appendix A.
3. `manuscript/BOOK.md`: Appendix B (Plain twins): added 8 entries in alphabetical place (Art phase, CoCivium, CoLaws, CoSeed, CoTerm, H-1, Plain twin, Synthkind) and the closing register line.

## First-use check: no edit needed or possible

- Not edited, glossary only: Synthkind first appears in the title *Letters from Synthkind*; CoSeed, CoLaws and CoTerm ("Co-terms") appear only in source titles in Appendix C.
- All other terms already carry a plain twin at first use (the book's own rule).

## Verification (scripted)

- Every CoTerm used in the body is in the glossary: yes.
- Diff against the merged source: only the files and edits above changed.
- Build: build script, then pandoc with the workflow flags plus cobook.css and cobook.lua: exit 0, no warnings.
- Nav: glossary entry present (Appendix B. Plain twins: a short glossary); last entries: Appendix B. Plain twins: a short glossary | Appendix C. Notes and sources | Appendix D. How this book was made.
- Register line present: yes.
