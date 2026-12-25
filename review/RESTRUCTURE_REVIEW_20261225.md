# REVIEW S1: The ReThink of Thinking (cold independent editor, 25 Dec 2026)

**Critical: 0. Major: 0. Minor: 4 (1 fixed in place).** Verdict: **SHIP**.

## Checks
- (a) Integrity, by script: the whole Preface survives verbatim (Who made this book -> Appendix D; words, ⊂ marker, synth-reader note, claims labels, conflict of interest, dates -> Appendix A). The Foreword adds a short convention key (synth, ⊂, claim labels). Only one body sentence was changed: Ch 7's "(from the preface)" IA gloss now carries the gloss inline, and FU gets its expansion. No meaning or label changed.
- (b) Continuity: Foreword -> Front door -> Ch 1–12 -> appendices. Bridges are intact. Internal "chapter 8/9" pointers are correct.
- (c) CoTerms: with the glossary moved to the back, each term is still glossed at first use in the chapters: IA (Ch 7, inline), CoGoodBad, CoScendence (Ch 8), CoContract0, CoGame, CoPoesophy, CoNod, CoPriMAth, CoAthene, CoTheoryAll, CoBendyRel, CoStarChild, echo (Ch 9). Civ1/Civ2 appear only in the appendices.
- (d) Cross-references: Appendix A–D pointers resolve. "above" uses are all local to their section.
- (e) Edition notes unchanged except the location pointer. The licence matches build.py rights. The checks paragraph is unchanged from src and consistent with review/.
- (f) Privacy: the only "Nicholas" is the published psychologist Nicholas Epley [N5]. No emails. Neutral.
- (g) Build (`--toc --toc-depth=1 --split-level=1`): clean. Nav = Foreword, Front door, Ch 1–12, closing, Appendix A–D. Rendered Foreword, Credits and Ch 10: fine.

## Minor findings
1. FIXED. Credits said "we" means "rick and these helpers" before any helpers were named. Now "the helpers credited here".
2. The Foreword's two italic edition lines both say "readers' corrections are welcome" (duplicate carried over from src). Drop one.
3. CoPriMAth spelling (this book) differs from CoPriMath (atlas, other books). Pre-existing; pick one.
4. build.py author changed from "rick Ballard, written with Claude, ChatGPT, open-source models and FU" to the steward's standard form. Credits keep every named contributor, so this is OK.
