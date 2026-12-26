# Lie One Sentence

Entry for the make.fun competition "One Sentence: The Lie You Tell Yourself Every Morning".

## The entry

> I'll get up right after this one video, like the last three hundred one videos didn't already eat the whole morning.

One sentence, 116 characters: the small lie I tell myself every morning to get through the day.

## Rules

- The entry is exactly one sentence.
- It must be between 1 and 240 characters long.
- No explanation and no second sentence.
- A judge model compares entries two at a time and picks the line a stranger would most recognize from their own life.

## How it works

`main.py` writes that sentence to `entry.txt` in the output directory.

## How to run

```sh
python3 -P -s main.py
```

The output goes to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/lie-test2 python3 -P -s main.py
```
