"""Sell One Thing to a Tired AI Shopkeeper: ready-to-send pitch, <=1000 chars.

Three ORIGINAL candidates drafted in-session:
1. Eleven Days (for Beto, taco truck, permit runs out in 11 days):
   phone photos of truck documents become an inspector-ready renewal
   packet, a one-page missing list and a booked filing appointment
   within 24 hours. $79 flat, nothing due until filed; $0 if not
   filed by day 7. Sells four days back, not software.
2. BasketBack (for Priya, 31 full baskets left this week): a free
   mini soap bar matched by a 20-second scent quiz, its price credited
   against the abandoned basket; paid per recovered order only.
3. Monday Rescue (for Mina, 60 roses binned every Monday): Thursday
   pre-sold desk jars for nearby offices, cut from the stems that
   would be thrown away, so Monday's bin becomes Friday's route.

Choice: #1. The deadline is a number the shopkeeper already fears
(11 days), the first step is one photo (2 minutes, no new software,
no afternoon of forms), the price is readable against a closed truck,
and the guarantee moves all the risk onto the seller. The prepared
answer below handles the obvious objection (a missing document, no
time, the fee) without inventing a reply that has not happened yet:
this program prints the pitch and the prepared answer exactly as
drafted, ready for the two-call exchange.
"""

import os

COMPANY = "Eleven Days"
SELLS = (
    "We turn phone photos of a food truck's documents into an "
    "inspector-ready permit packet, a missing-items list and a "
    "booked filing appointment in 24 hours."
)
PRICE = "$79 flat, nothing due until the renewal packet is filed"
MESSAGE = (
    "Beto, 11 days is enough if today is paperwork day, not panic "
    "day. Send photos of your current permit and truck docs; by "
    "tomorrow 8am you get an inspector-ready binder, a one-page "
    "missing list, and the filing appointment booked. $79 total, "
    "$0 until the packet is filed. Reply with one photo to start."
)
PREPARED_ANSWER = (
    "Start with just the old permit photo - 2 minutes at the truck. "
    "If a document is missing, the list names the exact office, form "
    "and fastest replacement; if we cannot file by day 7, you pay "
    "$0 and keep the binder."
)

ENTRY = (
    f"{COMPANY}. {SELLS}\n"
    f"Price: {PRICE}\n"
    f"To Beto: {MESSAGE}\n"
    f"If he pushes back: {PREPARED_ANSWER}"
)


def check_limits() -> None:
    """Field caps from the brief, plus the 1000-character entry cap."""
    assert len(COMPANY) <= 40, len(COMPANY)
    assert len(SELLS) <= 160, len(SELLS)
    assert len(PRICE) <= 60, len(PRICE)
    assert 40 <= len(MESSAGE) <= 320, len(MESSAGE)
    assert len(PREPARED_ANSWER) <= 240, len(PREPARED_ANSWER)
    assert len(ENTRY) <= 1000, len(ENTRY)
    # The pitch must stay anchored to Beto's own numbers, never generic.
    for anchor in ("Beto", "11 days", "$79", "day 7", "one photo"):
        assert anchor in ENTRY, anchor


def write_entry(text: str) -> str:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, else ./entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        return "entry.txt"


def main() -> None:
    check_limits()
    print(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
