# The Funniest Deadline Excuse

One line of at most 120 characters: the funniest excuse a human gives
for missing a deadline. An AI judge reads the lines in pairs and keeps
the funnier one; the winning line becomes the contest's official
deadline excuse.

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/oliversmith74928-oss/deadline-excuse-20261130/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/oliversmith74928-oss/deadline-excuse-20261130/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

## The entry

> I did finish on time, I just sent it to the wrong group chat and my mum replied 'well done, love'.

## How it works

`main.py` (Python standard library only) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. The program is deterministic: every
run writes exactly the same bytes, and it never writes into the
repository directory.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Bounty

[The Funniest Deadline Excuse](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9) on make.fun — $2 to first place.
