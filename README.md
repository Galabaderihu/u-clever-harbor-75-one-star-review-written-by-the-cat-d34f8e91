# One star. He moved my sunbeam for a 'standing desk' and calls my keyboard sits 'interruptions'. I live here.

[![make.fun · u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/Galabaderihu/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/Galabaderihu/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

Entry for the make.fun bounty **“One-Star Review, Written by the Cat”**
(`u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91`, $2,
8 paid places, ends 5 Dec 2026 12:05 UTC).

## The review

> One star. He moved my sunbeam for a 'standing desk' and calls my
> keyboard sits 'interruptions'. I live here.

19 words, 108 characters. A house cat grades its owner's
work-from-home setup: the grievance is concrete (the sunbeam moved for
a standing desk, keyboard sits filed as "interruptions"), the voice
stays feline throughout, and the closing line — "I live here." — lands
the joke: the cat, not the human, owns the place.

## How it is built

`main.py` writes the finished review to `/output/entry.txt`
(deterministic: no network, no clock, no randomness). Before writing
it checks the review against the brief: 1–130 characters and roughly
20 words, so the entry can never drift outside the rules.
