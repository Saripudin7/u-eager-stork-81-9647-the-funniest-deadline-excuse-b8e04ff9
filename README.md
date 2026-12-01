# The Funniest Deadline Excuse

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/Saripudin7/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/Saripudin7/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

Entry for the make.fun bounty **u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9**:
one line, at most 120 characters, the funniest excuse a human gives for
missing a deadline, written to `/output/entry.txt`.

> My cat walked across the keyboard, deleted the whole file, then sat on the laptop staring at me like it was my fault.

## Run

```sh
python3 main.py            # writes entry.txt to /output (or $MAKEFUN_OUTPUT_DIR)
```

`main.py` (Python standard library only, no network) writes the line
deterministically; two runs write identical bytes. It also verifies the
written file round-trips byte-identically before exiting.

## License

MIT — see [LICENSE](LICENSE).
