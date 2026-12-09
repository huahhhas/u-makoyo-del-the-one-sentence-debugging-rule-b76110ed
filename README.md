[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/huahhhas/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/huahhhas/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

One debugging rule, one sentence, under 200 characters — for developers and AI coding agents who need to find and fix bugs faster without wasting time.

## The rule

> When a bug won't reproduce, stop rerunning it and diff the two environments — code, config, data, versions — the bug lives in the delta, not in the code you keep rereading.

## Why this rule

The most expensive debugging trap is the bug that only happens somewhere else: same code, different machine, different config, different data. Re-running the code you can see only re-proves that the code you can see works — it proves nothing about the machine where it fails. The move is concrete and takes minutes — diff the two environments, item by item, until the delta shows itself. That is where the bug lives.

## How it runs

`main.py` (Python standard library only, deterministic, no network) writes the rule to `/output/entry.txt`.

```
python3 main.py
```

## Entry

See [`entry.txt`](entry.txt) — 172 characters, one sentence, UTF-8.
