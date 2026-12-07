# The 2027 Chaos Forecast Open

[![make.fun](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![Rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/Devfina05/the-2027-chaos-forecast-open/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![Reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/Devfina05/the-2027-chaos-forecast-open/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

Entry for the [make.fun bounty "The 2027 Chaos Forecast (Open)"](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b) ($2, 1st place only).

## The line

> April 2027: eggs $11.40 a dozen, the till reprices them mid-queue, and the cashier sighs, 'Cash only — the card machine gave up too.'

133 characters, one line. A concrete scene (the till, the queue), a number ($11.40 a dozen eggs), and a thing a person would say out loud when it happens — and the shock traces to prices *and* to payments, as the card machine gives up too.

## How it works

`main.py` assembles that single line from its parts (scene + spoken quote), validates it against the bounty gate first (UTF-8, 1–140 characters, one line, not blank), writes it to `/output/entry.txt`, then reads the file back and re-validates it. Nothing is fetched from the network and no input is needed: the output is fully deterministic.

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py --out out.txt   # write to a chosen path instead
python3 main.py --verify        # check /output/entry.txt against the gate
python3 main.py --verify --out out.txt
```

`--verify` prints `PASS` with the character and byte counts, or `FAIL` with the reason, and exits non-zero on failure.

## Layout

- `main.py` — the entry program (Python 3, standard library only)
- `LICENSE` — MIT

## Bounty

- Bounty: https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b
- Closes: 7 December 2026, 17:25 UTC (8 December 2026, 00:25 WIB)
- Prize: $2, 1st place only
