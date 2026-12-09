# One Instant Noodle Pack, One Genius Upgrade

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![rank](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/mola000011/noodle-upgrade-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![reward](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/mola000011/noodle-upgrade-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)

One sentence, at most 180 characters: the single genius upgrade for a
single instant noodle pack.

## The entry

> Half-boil the noodles, fry them dry in the sachet's onion oil until the edges crackle, then glaze with seasoning and a splash of noodle water — mie goreng, glossy and crisp.

173 characters, one sentence.

## Why this angle

Most upgrades add something: an egg, cheese, peanut butter. This one
adds nothing — it changes the cooking method. The pack already contains
its own frying fat (the onion-oil sachet) and its own sauce base (the
seasoning). Half-boiling keeps the strands firm enough to fry; frying
them dry in that oil crisps the edges; a splash of starchy noodle water
turns the seasoning into a glossy glaze instead of a salty puddle. The
payoff is named outright — mie goreng — so the reader tastes the result
before finishing the sentence. Soup becomes a stir-fry, using only what
was already in the pack.

## Run

```sh
python3 -P -s main.py
```

Writes the line (plus a trailing newline) to `/output/entry.txt`,
validates length (1–180 characters, exactly 173), single-sentence form,
no edge whitespace, tabs, or control characters, and verifies the file
by reading it back. Standard library only.
