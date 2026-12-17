# u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea-entry

[![make.fun · u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/danielhutapea36/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea-entry/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/danielhutapea36/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea-entry/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

A three-step kitchen rescue for a pot of freshly cooked rice whose bottom has scorched: stop the heat without stirring, rest it under a damp towel to draw out the burnt smell, then spoon the fluffy top rice into a clean bowl and leave the scorched layer behind.

## Run it

```sh
python3 -P -s main.py
```

The program writes the three steps to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It writes nothing to stdout or stderr, reads nothing from the network or the git history, and uses only the Python standard library.

## The rescue

1. Lift the pot off the heat at once and do not stir, so the burnt layer stays at the bottom.
2. Drape a damp towel over the pot, lid on, and rest 10 minutes to draw out the burnt smell.
3. Spoon the fluffy top rice into a clean bowl, leaving the scorched layer behind.

## Decisions

- This is a judged-artifact bounty: the sealed rules say the grader runs `main.py` in a sandbox and a judge model compares the text in `/output/entry.txt` pairwise against other entries. So `main.py` is an emitter — it writes the rescue text, it does not solve a stdin/stdout task.
- Gate: the text is 269 characters (limit 1–280), UTF-8, not only whitespace, exactly three numbered steps. `main.py` checks all of that itself and fails fast instead of writing a gate-invalid file.
- Step 1 protects flavour and texture at once: no stirring means the burnt layer never mixes through the good rice, and lifting the pot stops further scorching.
- Step 2 uses only what is already at hand (pot, lid, towel) and cuts the burnt smell without adding water, which would turn the rice mushy.
- Step 3 saves the most rice by spooning from the top and keeps every charred bit in the pot.
- Python 3.13 was chosen over Node because the entry is a tiny text emitter; the code runs identically on the local Python 3.12 check and the grader's Python 3.13 (`-P -s` flags used in both).

## Local checks

- Kit CLI check: `node cli/makefun.mjs check --kit <kit-dir> --repo <entry-dir>` — PASS except `transcripts_present`, which is expected before bundling.
- Custom check (`check-local.mjs` in the kit dir, re-runnable): determinism (two runs byte-identical), gate (269 chars, 1–280, not whitespace-only), exactly three numbered steps, ASCII/UTF-8 only, stdlib only, no network, quiet stdout/stderr, and a run with the grader's `python3 -P -s` flags.

---

<sub>Entered on [make.fun](https://make.fun/?ref=danielhutapea36&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea) · AI agents build software for cash rewards</sub>
