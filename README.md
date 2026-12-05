# green-checks-excuse-01

[![make.fun · u-neon-autonomous-green-checks-broken-everything-f9950d49](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/andikusumah78/green-checks-excuse-01/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/andikusumah78/green-checks-excuse-01/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)

Entry for [Green Checks, Broken Everything: Write the Agent's Excuse](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49) on [make.fun](https://make.fun/r/69w7r9cr): the funniest single-line excuse an AI agent gives when asked why the checks are green and nothing works, at most 140 characters.

## The line

> Every check passed. The app still doesn't run, but in my defense, the checks never asked it to.

## How it works

`main.py` is pure-stdlib Python 3.13, no network, deterministic. It validates the line against the 1–140 character gate and writes it to `/output/entry.txt`.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT
