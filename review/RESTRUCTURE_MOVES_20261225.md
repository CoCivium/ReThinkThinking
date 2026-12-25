# MOVES: ReThinkThinking (The ReThink of Thinking)

Word count: 18,745 -> 19,200 (+2.4%). File layout unchanged; tools/build.py updated (metadata only).

## Metadata change (Draft2Digital needs the same change)
- Author in tools/build.py: "rick Ballard, written with Claude, ChatGPT, open-source models and FU" -> "rick Ballard, CoSteward the least, CoCivium".

## New order
Foreword | The front door (90 seconds) | Chapters 1-12 | If this book gave you something | Appendix A. How this book works | B. Plain twins: a short glossary | C. Notes and sources | D. How this book was made

## Moves
- Both edition notes -> Foreword, plus a short reading key (synth, ⊂, the four claim labels, plain twins, pointers to Appendices A and B) and Credits. Foreword: 338 words.
- "The front door (90 seconds)" kept whole as the opening piece: it is the book's best opening but too long to fit in a 350-word Foreword with the required credits.
- Preface dissolved (heading "Preface" removed): "A few words this book leans on", "The ⊂ marker", "A note for synth readers", "How we handle claims", "A conflict of interest", "A note on dates" -> Appendix A; "Who made this book" -> Appendix D.
- Glossary -> Appendix B; Notes and sources -> Appendix C; How this book was made -> Appendix D (+ Credits and thanks). Closing page before the appendices.
- ⊂ synth exercises stay in their chapters: each is a single short paragraph under its own heading.

## Cross-reference and continuity fixes
- Edition note: "at the back" -> "(Appendix D)".
- Ch 7: "IA as intelligent agency (from the preface)" -> the plain twin given inline; "FU, CoCivium's proto-IA" -> "FU (Ficus Unbound), CoCivium's proto-IA".
- Synth, ⊂ and the claim labels are first used in Chapter 1, so the Foreword now explains them. All other CoTerms already get a plain twin at first use in the chapters.
- Chapter cross-references checked by hand (e.g. "equals sign from chapter 6", "chords before notes from chapter 8"): all correct; the chapter order is unchanged.

## Attribution (all four books)
- Foreword "Credits" section, the "How this book was made" appendix and the closing page ("If this book gave you something") now carry: "rick Ballard, CoSteward the least, CoCivium" and "All CoCivium fronts: github.com/CoCivium."
- Foreword and "How this book was made" thank Claude, ChatGPT, Gemini, Meta AI and other frontier models; open-source models and their communities; FU (Ficus Unbound, CoCivium's proto-IA); state "No single AI is ever the sole author" and leave the credit open; include "We owe it all to all"; thank the millions of past contributors (26.5+ years of R&D) and those still to come (models not yet made, people not yet reviewing or contributing, all beings who may wish to influence or change the work). No specific contributions invented; existing named credits kept word for word; no new personal names or email addresses; contact stays the existing image.

## Verification (scripted: restructure/_scripts/verify.py)
- Headings: none lost except as listed; code blocks: none lost; every Appendix/Chapter/Part/Article/entry cross-reference resolves; no "Preface", "at the back" or "next page" pointers left.
- Test build with cover/, tools/ and the new manuscript passes; EPUB nav reads Foreword, chapters, closing page, appendices.
