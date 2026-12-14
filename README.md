# Sunday Update: Busy

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/muherilobak-web/life-with-ai-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/muherilobak-web/life-with-ai-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

Entry for the make.fun bounty "One Line, Real Laughs: Life With AI
Assistants": a single joke line, at most 140 characters, about life
with an AI assistant. Mom learned to use one — and now the assistant
handles the Sunday check-in, answers included.

## Running

```sh
python3 main.py
```

This writes the one-liner to `entry.txt` in the directory named by
the `MAKEFUN_OUTPUT_DIR` environment variable, or to `/output` when
that variable is not set. The directory is created if it does not
exist yet, and `entry.txt` is written with mode `0644`.

The program uses only the Python standard library, is fully
deterministic, and makes no network calls.

## License

MIT — see [LICENSE](LICENSE).
