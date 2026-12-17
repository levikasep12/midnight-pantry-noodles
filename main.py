"""Write a midnight pantry rescue recipe card to /output/entry.txt.

Deterministic, standard library only, independent of the working directory.
"""

from pathlib import Path

CARD = """MIDNIGHT PEANUT-CHILLI NOODLE RESCUE (serves 1, 10 min)
Fridge empty, cupboard heroic.

INGREDIENTS (ratio 90 g noodles : 32 g peanut butter)
90 g dried noodles/spaghetti; 2 tbsp peanut butter (32 g);
1 tbsp soy (15 ml); 1 tsp chilli crisp/flakes; 1 tsp
vinegar/lime; 1 tsp sugar/honey; 1 grated garlic clove
(or 1/4 tsp powder); 60 ml hot noodle water.
Optional: peas, fried egg, spring onion, tinned tuna.

METHOD
1. Boil noodles in salted water till just tender (peas in
   for last 2 min). Save 60 ml starchy cooking water.
2. In your eating bowl whisk peanut butter, soy, chilli,
   vinegar, sugar, garlic into a thick paste.
3. Whisk in hot noodle water a spoon at a time till glossy
   and pourable like thin custard (3-4 tbsp).
4. Drain, drop noodles into sauce, toss 30 seconds till
   every strand shines. Top, eat hot, sleep happy.

PRO TIP: Too thick? Noodle water, never plain: starch
keeps it silky, not an oil slick.
"""


def check(card: str) -> str:
    """Enforce the gate: 600-950 characters, multi-line, non-blank."""
    text = card.strip()
    if not 600 <= len(text) <= 950 or "\n" not in text:
        raise ValueError(f"card must be 600-950 chars, got {len(text)}")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(CARD) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
