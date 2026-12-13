[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/thanhvu261090/makefun-u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/thanhvu261090/makefun-u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

# One Line to Your Boss You'd Never Send

Entry for the make.fun bounty
[u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70):
one line, at most 200 characters, that you would say to your boss if
there were no consequences — naming the exact moment.

## The entry

> You renamed my 'Lunch' invite to 'Quick Sync (optional)', then talked for 47 minutes — my sandwich sat through more of that meeting than your agenda did.

153 characters: the calendar invite that quietly ate lunch, renamed
"optional" and then anything but.

## How to run

```sh
python3 main.py
```

`main.py` is standard-library only. It writes the entry line to
`entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR`
(default `/output`), creating that directory if needed, and prints
the line to stdout. Before writing, it asserts the line is a single
line within the bounty's 1–200 character gate, so a future edit
that breaks the limit fails loudly instead of scoring zero.
