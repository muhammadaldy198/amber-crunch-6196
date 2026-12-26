"""Write the one-line ramen recipe to /output/entry.txt."""

import os

LINE = (
    "Crisp 150g pork mince 5 min, whisk 2 tbsp sesame paste, 1 tbsp soy, "
    "1 tbsp chili oil as tare into 350ml chicken broth, add 90-sec noodles, "
    "bok choy, 6.5-min egg: crushed peanuts crunch last."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    assert "crunch" in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
