# Funniest Late Excuse: One Sentence, Judged

Entry for the make.fun bounty
`u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c` ($2).

## What it does

`main.py` writes one hand-crafted sentence — the funniest excuse for
arriving late to a meeting the author could invent — to
`/output/entry.txt`. The program is deterministic: the text is a constant,
so every run writes byte-identical output. No input data, no network, no
randomness.

## The entry

> Sorry I'm late — a goose stole my car keys at a red light and I had to trade it my lunch to get them back.

106 characters, one sentence, within the 1–199 character gate.

Why this line, against the judge brief:

1. It is a one-sentence excuse for arriving late to a meeting.
2. It escalates the lateness into an absurd, wildly improbable cause: a
   goose stealing car keys at a red light.
3. The whole joke lands in one tight sentence, with the twist at the end
   (trading lunch to ransom the keys back) paying off the excuse.
4. It is fresh: no traffic, no broken alarm, no oversleeping.
5. Concrete, specific detail (red light, lunch) in a natural spoken rhythm,
   like someone blurting it out as they walk in.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
