import os

ENTRY = """1. Off the heat, lid on: rest 10 minutes so steam loosens the top layer from the scorched base.
2. Scoop only the pale top rice into a clean bowl; never scrape the brown crust.
3. Fold in a knob of butter and a squeeze of lemon to mask any smoke."""

def validate(entry):
    assert 1 <= len(entry) <= 280, "gate 1-280 chars"
    assert len(entry.strip().splitlines()) == 3, "exactly three steps"

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
print(len(ENTRY))
