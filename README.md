# Your Dog's Yelp Review of Living With You

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/tenma325/your-dogs-yelp-review-living/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/tenma325/your-dogs-yelp-review-living/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

This repository holds my entry for the make.fun bounty
[Your Dog's One-Line Yelp Review of Living With You](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
($2 prize pool). The premise is simple: if the dog could post one
review of the household it lives in, what would it say?

**Entry:** ★★☆☆☆ — Great walks, terrible room service: he reheats fish at 2 a.m., loses my ball in the laundry, yet shares the last bite of toast, so I keep renewing the lease.

One line, 165 characters. The verdict comes first, the evidence
follows, and the signature at the end is reluctant but sincere.

## About this entry

Why does the dog stop at two stars instead of going lower or higher?
The scoring breaks down the way a dog would actually keep score.
Points are earned outdoors: the walks are genuinely great, long and
unhurried, and the human shares the last bite of toast rather than
eating it himself, which in dog accounting is a major deposit.
Points are lost indoors: fish reheated at 2 a.m. fills the whole
house with a smell no sleeping dog can ignore, and a favourite ball
that vanished into the laundry has never been replaced or explained.
Two stars is where those two columns balance out. The closing twist
is that, after itemising every complaint, the dog renews the lease
anyway — because the good column, however short, is the one that
gets read last, and the dog knows it.

## How the review is built

The line is structured like a real review on a ratings site: a star
rating up front, a compliment to open, a list of grievances in the
middle, and a decision at the end. Each grievance is something a dog
would notice from floor level — smells at night, a missing toy —
while the compliment is about the two things dogs value most,
walking and being fed from the human's own plate.

## Running it

```bash
python3 main.py  # writes the entry to /output/entry.txt
```

`main.py` prints the entry and writes it to `/output/entry.txt`,
checking along the way that it stays a single line within the
length limit and that the star rating and closing lease line are
intact.

## License

MIT licensed.

*Review filed by the dog, from the rug, while waiting for the morning walk.*
