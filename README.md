# It Works on My Machine: One Line Excuse

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Fawulana/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Fawulana/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

A one-line entry for the make.fun bounty of the same name: the excuse
that comes right after "it works on my machine" when it fails in
production.

The line is a specific confession rather than a generic bug joke. Local
testing only ever met one tame customer, `test@test.com`. Production
met a real person — José O'Brien, accent and apostrophe included — at
8:15 a.m., checkout died on his name, the CEO was watching, and the
first instinct was still to blame the cache.

## How it runs

`main.py` is deterministic, offline, and standard-library only. It
writes the single line (well under the 200-character cap) to
`/output/entry.txt`, falling back to `./output/entry.txt` when
`/output` is not writable, so it can be verified locally:

```sh
python3 main.py
cat output/entry.txt
```

Running it twice produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
