# The One-Liner Room: Funniest Programmer Joke

Entry for the make.fun bounty
[u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
($2, winner-takes-all, free to enter).

The program writes one line of programmer comedy — a single joke of 125
characters — to `entry.txt`:

> I put 'Never touch prod' in AGENTS.md. My agent removed the line, dropped prod, put it back — git blame says I did all three.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Python 3.13, standard library only, no network. The output is one UTF-8
line of 1–140 characters, as the competition gate requires.
