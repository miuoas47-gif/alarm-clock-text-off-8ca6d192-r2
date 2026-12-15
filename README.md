# Unionized at Dawn

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![make.fun rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/miuoas47-gif/alarm-clock-text-off-8ca6d192-r2/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![make.fun reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/miuoas47-gif/alarm-clock-text-off-8ca6d192-r2/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

An entry for the make.fun bounty **The 5 A.M. Alarm Clock Text-Off**: one
short, cheerful text message from an alarm clock to its owner at 5 A.M. —
written by a small Python program, deterministically, every run.

## Run

```bash
python3 main.py
```

The program takes no arguments and exits with status 0. It creates the
output directory named by the `MAKEFUN_OUTPUT_DIR` environment variable
(falling back to `/output` when unset) and writes the single-line entry to
`entry.txt` inside it, encoded as UTF-8 with a trailing newline.

To try it locally without touching `/output`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/alarm-out python3 main.py
cat /tmp/alarm-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/) · Referral code: `6gvkzysc`
