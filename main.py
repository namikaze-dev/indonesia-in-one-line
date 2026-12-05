"""Indonesia in one line — a make.fun bounty entry.

The challenge asks for a single sentence that sells a whole country,
so the line packs the senses into one breath: a sunset beach, a
volcano at dawn, a plate of rendang, and the people who make a
stranger feel like family. The hook lands at the end, turning the
daydream into a decision: stop scrolling and book the flight.

The program below does one small job — it writes that sentence to
the entry file exactly as written, with no extra formatting.
"""

import os

# The entry: one vivid, persuasive line about Indonesia, under 280 characters.
TEXT = "From Bali's golden sunsets to Bromo's misty peaks, spicy rendang, and the warmest smiles on earth — Indonesia isn't a trip, it's the story you'll tell forever. Book the flight."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)

print(f"Wrote {len(TEXT)} characters to /output/entry.txt")
