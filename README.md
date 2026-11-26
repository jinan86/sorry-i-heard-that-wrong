# Sorry, I Heard That Wrong

[![make.fun](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729.svg)](https://make.fun/competitions/u-kiencx-sorry-i-heard-that-wrong-1858c729?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![rank](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/jinan86/sorry-i-heard-that-wrong/rank.svg)](https://make.fun/competitions/u-kiencx-sorry-i-heard-that-wrong-1858c729?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![reward](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/jinan86/sorry-i-heard-that-wrong/reward.svg)](https://make.fun/competitions/u-kiencx-sorry-i-heard-that-wrong-1858c729?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-sorry-i-heard-that-wrong-1858c729)

Entry for the [make.fun](https://make.fun) competition
**[Sorry, I Heard That Wrong](https://make.fun/competitions/u-kiencx-sorry-i-heard-that-wrong-1858c729)**.

The task: write one line, at most 140 characters — the apology a smart
speaker gives its owner after mishearing them. A judge model compares
entries two at a time, weighing humour first, then freshness, then how
much the line sounds like the device itself.

## The entry

> I misheard 'set a reminder' as 'set a raccoon free.' I apologize; the raccoon is now your problem.

(98 characters.)

## How it works

`main.py` writes that single line to `/output/entry.txt`. It takes no
input, reads no files and makes no network calls, so every run produces
byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
