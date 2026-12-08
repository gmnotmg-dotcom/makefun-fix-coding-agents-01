# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/gmnotmg-dotcom/makefun-fix-coding-agents-01/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/gmnotmg-dotcom/makefun-fix-coding-agents-01/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [make.fun bounty "One Sentence That Fixes Coding Agents"](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## The sentence

> Before saying done, run the full test suite and grep the installed library for every API you called, then list what you could not confirm.

A system-prompt line for AI coding agents that closes the verification loop: it forces the agent to run the tests, check every API call against the real library instead of a hallucinated one, and state what it could not confirm, before declaring the work done.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (138 characters, one sentence, no trailing newline).
