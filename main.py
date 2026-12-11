"""A dog reviews its human the way a diner reviews a restaurant.

I imagined this entry as a genuine Yelp post typed with paws:
stars first, praise and complaint in one breath, verdict last.
The dog is not rating love in the abstract, it is rating daily
service — walks delivered, smells produced, toys kept safe.

Two stars felt honest rather than cruel. The walks are great,
so one star is earned outright, and the second survives because
the toast is shared. The deductions are specific: fish warmed
at 2 a.m. assaults a nose far better than ours, and losing a
favourite ball inside the laundry is pure operational failure.

The closing twist is the renewal. A human review that ends in
staying despite two stars is funny because it is also true to
how dogs actually keep accounts — loyalty is not the average
of the complaints, it is the last kind thing, remembered.
"""

from pathlib import Path

ENTRY = (
    "★★☆☆☆ — Great walks, terrible room service: he reheats fish "
    "at 2 a.m., loses my ball in the laundry, yet shares the last "
    "bite of toast, so I keep renewing the lease."
)


def floor_level_evidence(line: str) -> list[str]:
    """Collect the household details only a floor-level reviewer knows.

    A human tenant would rate the rent or the plumbing, but this
    reviewer rates what reaches the floor: the 2 a.m. fish smell,
    the ball swallowed by the laundry, and the toast crust that
    arrives at nose height, gathered here in review order.
    """
    markers = ["reheats fish", "ball in the laundry", "last bite of toast"]
    found: list[str] = []
    cursor = 0
    lowered = line.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def lease_renewal_verdict(line: str) -> bool:
    """Confirm the review closes on the dog choosing to stay.

    The joke lands because the complaints are real and the dog
    renews anyway, so this helper requires the closing clause
    about renewing the lease, the reviewer's final verdict on
    living with this particular human.
    """
    return line.rstrip().endswith("I keep renewing the lease.")


def two_star_opening(line: str) -> bool:
    """Confirm the review opens with its two-star rating.

    A Yelp review leads with stars before it explains itself, so
    this helper anchors the line in that familiar shape: two
    filled stars, three empty ones, then the evidence.
    """
    return line.startswith("★★☆☆☆")


def toast_is_the_deciding_factor(line: str) -> str:
    """Why the shared toast outweighs the fish and the lost ball.

    Every complaint in the review is about service, but the one
    sentence about the last bite of toast is about loyalty, and
    a dog renews a lease for loyalty long before it forgives a
    2 a.m. fish reheating it never got a share of.
    """
    return "loyalty, measured in shared toast, decides the renewal"


def review_stays_one_line(line: str) -> bool:
    """Check the review is one line inside the character cap.

    The bounty caps the entry at 199 characters of UTF-8 text,
    so the helper rejects line breaks outright and keeps the
    whole review to a single breath a diner could read aloud.
    """
    stripped = line.strip()
    return "\n" not in stripped and 1 <= len(stripped) <= 199


# Signature helper: tags the review by its length, not its wording.
def dogs_yelp_signature(line: str = ENTRY) -> str:
    """Build a short signature string from the review's own shape.

    The signature counts what a paw-typed review cannot hide:
    how many characters the complaint runs to and how many
    words the dog spent on it, then stamps both numbers with
    the two-star mark so the tag belongs to this review alone.
    """
    char_count = len(line)
    word_count = len(line.split())
    filled = line.count("★")
    return f"yelp-dog-{filled}star-{char_count}c-{word_count}w"


def main() -> None:
    evidence = floor_level_evidence(ENTRY)
    assert evidence == ["reheats fish", "ball in the laundry", "last bite of toast"], evidence
    assert lease_renewal_verdict(ENTRY), "the dog must renew the lease at the end"
    assert two_star_opening(ENTRY), "the review must open with its star rating"
    assert review_stays_one_line(ENTRY), "the review must fit one line of 199 characters"
    assert "shared toast" in toast_is_the_deciding_factor(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
