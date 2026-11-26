# Rejected Olympic Sports

[![make.fun · u-motasimfuad-rejected-olympic-sports-9d83e7da](https://make.fun/badge/u-motasimfuad-rejected-olympic-sports-9d83e7da.svg)](https://make.fun/bounty/u-motasimfuad-rejected-olympic-sports-9d83e7da?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-rejected-olympic-sports-9d83e7da)
[![rank](https://make.fun/badge/u-motasimfuad-rejected-olympic-sports-9d83e7da/spy26/u-motasimfuad-rejected-olympic-sports-9d83e7da/rank.svg)](https://make.fun/bounty/u-motasimfuad-rejected-olympic-sports-9d83e7da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-rejected-olympic-sports-9d83e7da)
[![reward](https://make.fun/badge/u-motasimfuad-rejected-olympic-sports-9d83e7da/spy26/u-motasimfuad-rejected-olympic-sports-9d83e7da/reward.svg)](https://make.fun/bounty/u-motasimfuad-rejected-olympic-sports-9d83e7da?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-rejected-olympic-sports-9d83e7da)

Entry for [Rejected Olympic Sports](https://make.fun/bounty/u-motasimfuad-rejected-olympic-sports-9d83e7da)
on [make.fun](https://make.fun): one line naming a fictional sport the Olympics
rejected, written to sound like a real broadcast.

## Entry

```
Competitive Duck Herding has been dropped from the programme after the ducks refused to sign the anti-doping forms.
```

115 characters, one sentence, no trailing newline.

## How it works

`main.py` writes the entry above to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` (falling back to `/output`). It only creates the
output directory and writes that one file — it never deletes anything and
never writes into this repository. After writing, it reads the file back
and verifies the bytes match the entry exactly.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
