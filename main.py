"""Print the one-sentence bus excuse."""
from pathlib import Path


def main() -> None:
    text = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").strip()
    print(text)
    try:
        output = Path("/output")
        if output.is_dir():
            (output / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
