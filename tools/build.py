import pathlib
meta = '''---
title: "The ReThink of Thinking"
subtitle: "How borrowed human pictures steer research, and how minds of every kind might learn to think past them"
author: "rick Ballard, written with Claude, ChatGPT, open-source models and FU"
lang: en
rights: "Free living edition, CC BY-SA 4.0. Source and history: github.com/CoCivium/ReThinkThinking"
cover-image: cover/cover.jpg
---

'''
body = pathlib.Path("manuscript/BOOK.md").read_text(encoding="utf-8").replace("\r\n", "\n")
pathlib.Path("_book.md").write_text(meta + body, encoding="utf-8")
print("ok")
