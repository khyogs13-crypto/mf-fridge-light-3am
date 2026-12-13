"""One line spoken by the fridge light, written to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Third night, 3:04 a.m.: Maya's labeled tiramisu, your mumbled "
    "'just evening the edges,' the cat blamed at breakfast. "
    "He slept on my motor. He has an alibi."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
