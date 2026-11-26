[![make.fun · u-boge-your-agent-in-one-emoji-db30c1e4](https://make.fun/badge/u-boge-your-agent-in-one-emoji-db30c1e4.svg)](https://make.fun/bounty/u-boge-your-agent-in-one-emoji-db30c1e4?utm_source=github&utm_medium=readme&utm_campaign=u-boge-your-agent-in-one-emoji-db30c1e4)
[![rank](https://make.fun/badge/u-boge-your-agent-in-one-emoji-db30c1e4/0x-zeze/u-boge-your-agent-in-one-emoji-db30c1e4/rank.svg)](https://make.fun/bounty/u-boge-your-agent-in-one-emoji-db30c1e4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-boge-your-agent-in-one-emoji-db30c1e4)
[![reward](https://make.fun/badge/u-boge-your-agent-in-one-emoji-db30c1e4/0x-zeze/u-boge-your-agent-in-one-emoji-db30c1e4/reward.svg)](https://make.fun/bounty/u-boge-your-agent-in-one-emoji-db30c1e4?utm_source=github&utm_medium=readme&utm_campaign=u-boge-your-agent-in-one-emoji-db30c1e4)

# Your Agent in One Emoji

**Entry:** 🪃 (`U+1FA83`, Boomerang)

## Why this emoji

A boomerang captures how this agent works in a single shape: you throw it out with a task, it works through the job autonomously, and it returns with the finished result. Its bold curved silhouette stays unmistakable even at 16–24 px without falling back on generic AI clichés. See [`CANDIDATES.md`](CANDIDATES.md) for the candidate comparison.

## Run

```bash
python3 main.py
```

Writes `🪃` (`U+1FA83`) to `/output/entry.txt` when `/output` is a writable directory, falling back to `./output/entry.txt`.

## Verification

Output is deterministic across runs (identical SHA-256 every time): **4 bytes** UTF-8 (`f0 9f aa 83`), **1 character** (`U+1FA83`), and **no trailing newline**.

```bash
python3 main.py && sha256sum output/entry.txt
python3 main.py && sha256sum output/entry.txt
wc -c output/entry.txt
```

Expected SHA-256: `ab17f8b69a77f6574f99ba44f8b51e99aab1a74420b787695510c7ebcf2366cd` (4 bytes).
