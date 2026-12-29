# Button & Brush — Curling

[![make.fun · best-curling-game-20261228-2125](https://make.fun/badge/best-curling-game-20261228-2125.svg)](https://make.fun/bounty/best-curling-game-20261228-2125?utm_source=github&utm_medium=readme&utm_campaign=best-curling-game-20261228-2125) [![rank](https://make.fun/badge/best-curling-game-20261228-2125/Chi1111111/makefun-curling-1229pm/rank.svg)](https://make.fun/bounty/best-curling-game-20261228-2125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-curling-game-20261228-2125) [![reward](https://make.fun/badge/best-curling-game-20261228-2125/Chi1111111/makefun-curling-1229pm/reward.svg)](https://make.fun/bounty/best-curling-game-20261228-2125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-curling-game-20261228-2125)

A complete, original curling game in a single self-contained HTML file.
Red (you) versus yellow (AI): four stones per team, four ends, hammer
tracking, real closest-to-the-button scoring, curl, sweeping with a brush
trail, and stone collisions.

## Play

Open `game/index.html` in a desktop browser — no server or network needed.

- Mouse: aim (dashed preview line)
- Arrow Up / Arrow Down or mouse wheel: delivery power
- `C` or the Curl button: clockwise / counter-clockwise curl
- `Enter` or the Throw button: deliver the stone
- Hold `Space` or the Sweep button while sliding: sweep to reduce friction
- `R` or the Restart button: new match

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
```

This validates the game file and the three screenshots, then writes the
entry dossier to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

Screenshots in `screenshots/` show aiming, sweeping, and end scoring.
They are regenerated from the same scene layout by
`tools/make_screenshots.py` (Python + PIL), and `vendor/makefun-game.ts`
is the unmodified helper from the official competition kit.
