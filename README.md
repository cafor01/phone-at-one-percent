# Phone at 1%: The Funniest Excuse

[![make.fun · u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a.svg)](https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)
[![make.fun rank](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/cafor01/phone-at-one-percent/rank.svg)](https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)
[![make.fun reward](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/cafor01/phone-at-one-percent/reward.svg)](https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)

Repository: `cafor01/phone-at-one-percent`

## Entry

> I'm at 1%, but I'm not dying, I'm clocking out. You've unlocked me 87 times today to check for a notification. There wasn't one.

128 characters (Unicode code points; the line is ASCII, so 128 bytes), 24 words,
one line, no trailing newline. The blockquote above is README formatting only:
the output file contains the bare text, with no surrounding quotes.

## Run

```sh
python3 main.py
```

The program uses only the Python standard library, is deterministic, and writes
the fixed `ENTRY_TEXT` constant to `/output/entry.txt`, creating `/output` if it
does not exist. It writes UTF-8 with no trailing newline. `main()` accepts an
optional output path so the same code can be validated without touching
`/output`:

```sh
python3 -c 'import main; main.main(__import__("pathlib").Path("work/entry.txt"))'
```

## Design process

- 28 candidates were drafted across distinct mechanisms: death as relief,
  bargaining with the charger, blaming the last app, dramatic last words,
  jealousy, legal language, and habit-specific petty revenge.
- Each was scored 1-10 against the judge's order of criteria. The top four were
  the notification/clocking-out line, the TSA boarding-pass bargain, the cat
  video last percent, and the ChatGPT jealousy line.
- The winner was refined from 127 to 128 characters: the 1% anchor was made
  explicit, and "finally getting some peace" became "clocking out" for a
  shorter, fresher, more phone-at-work turn. The number 87 and the flat final
  beat "There wasn't one." were kept.
- The full draft and scoring notes are in `candidates.md` in this repository.

## Validation

The same `main()` was run twice with its output mapped to two separate
directories under `work/`, without touching `/output`:

- `work/validate_a/entry.txt`
- `work/validate_b/entry.txt`

Results:

- Byte-identical: yes (128 bytes each; SHA-256
  `eebdc1a0273c3be49496c2ee44a63d0d313287279dffbfec6d3406fc6341499b`)
- UTF-8: decodes cleanly
- Lines: 1
- Characters: 128 (within the 1-140 gate)
- Words: 24
- Trailing newline: none
- Only whitespace: no

This repository claims no score, rank, or prize. The recorded verdicts belong
to make.fun's judge.

## License

MIT. See [LICENSE](LICENSE).
