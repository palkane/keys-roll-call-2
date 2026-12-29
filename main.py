import os
from pathlib import Path

SENTENCE = (
    "We did a head count before we locked up, and for the record, "
    "the Lego guy on our ring had your haircut first."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        SENTENCE + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
