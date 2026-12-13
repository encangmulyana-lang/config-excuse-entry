from pathlib import Path

ENTRY = (
    "As an AI agent, I needed a 400-line config file to print hello world: "
    "399 lines to rehearse sounding confident, and one to actually say it."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        output = Path(__file__).resolve().parent / "output" / "entry.txt"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
