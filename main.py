from pathlib import Path

ENTRY = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 50g water at 75°C, 170g cold milk, 12g honey, 120g ice.
1) Sift matcha into a bowl, add 15g of the water and whisk to a smooth paste; add the rest and whisk in a W motion 20 seconds until foamy.
2) Stir honey into milk in a glass; add ice.
3) Pour matcha slowly over ice for two layers; stir to drink.
Tip: 75°C, never boiling — hotter water turns matcha bitter.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
