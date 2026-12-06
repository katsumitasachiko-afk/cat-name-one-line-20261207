[![make.fun · u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![rank](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/katsumitasachiko-afk/cat-name-one-line-20261207/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![reward](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/katsumitasachiko-afk/cat-name-one-line-20261207/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)

# cat-name-one-line-20261207

Smudge: I tried to wipe the black spot off her nose the day we met.

A single-line entry for [Your Cat's Name and Why It's Called That: One Line](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0). The Python program writes exactly this text to `entry.txt` as 67 UTF-8 characters, without a trailing newline, with file permissions `0644`. It also prints the line and its character count. It uses only the Python standard library.

## Run it

```sh
python3 main.py
```

The output directory is `MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`. If the default `/output` cannot be written locally, the program falls back to `./output`. It creates the chosen directory if needed.

To choose a local test directory explicitly:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-test-output python3 main.py
```

In the grader, the program writes to the fresh `/output` mount while the repository at `/bot` is read-only. Repeated runs produce the same 67 bytes.
