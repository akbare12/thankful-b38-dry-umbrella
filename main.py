import os

# Dry Umbrella — a thank-you for the judge, written plain and slow.
# Deterministic: no randomness, no network, no clock. One fixed text,
# written to entry.txt inside MAKEFUN_OUTPUT_DIR (or "out" by default).
TEXT = "Thank you. Your umbrella came in soaked from the rain, dripping on the floor by the door. I take the umbrella from your hand, shake the water off outside, and open it wide to dry. Leave it there, open, while you read. Drop by drop the rain lets go. By morning it will stand dry again, and wait by the door for the next shower."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
