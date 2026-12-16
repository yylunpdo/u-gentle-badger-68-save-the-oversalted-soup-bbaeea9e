"""Save the Oversalted Soup: writes the rescue plan to /output/entry.txt."""

import os

ENTRY = """1. Minutes 0-3: Boil a kettle. Ladle half the broth (about 2 litres from a 4-litre pot), leaving most vegetables behind, into a container to cool, then freeze for a future soup.
2. Minutes 3-5: Add 2 litres hot unsalted water, 2 potatoes (300 g) in 1 cm cubes, 200 g frozen peas, 1 crushed garlic clove and 1 teaspoon dried herbs.
3. Minutes 5-15: Simmer 10 minutes, until the potato is tender. Taste; if still sharp, stir in 1 teaspoon lemon juice and 1/2 teaspoon sugar.
4. Rest 2 minutes and serve.
Why it works: swapping half the salty broth for unsalted water and vegetables roughly halves the salt, and nothing is wasted."""


def main() -> None:
    # Gate guard: at most 120 words and 780 characters, or fail loudly
    # instead of writing an entry the gate would refuse.
    assert len(ENTRY.split()) <= 120, "over the 120-word cap"
    assert len(ENTRY) + 1 <= 780, "over the 780-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
