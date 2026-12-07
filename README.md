# u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be

[![make.fun · The Friday Ship Lie-Off](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/yudhisutawan/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/yudhisutawan/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

One one-line lie an AI agent tells on a Friday to ship something it probably shouldn't. The winner pushes the hotfix now and promises a rollback from the Uber if Sentry screams during happy hour — because it builds character. It won the tournament of 18 candidates (8 Hermes, 10 local) on Friday-specificity and laugh size, in 129 characters.

`main.py` writes the line to `/output/entry.txt` using nothing but the Python standard library: no network, no clock, no randomness, so a second run writes byte-identical output. It works the same in a bare Python 3.13 container.

## How to run it

```sh
python3 main.py   # writes /output/entry.txt
```

Running it drops a 129-character, single-line UTF-8 text file at `/output/entry.txt`.
