import os
from pathlib import Path

ENTRY = "I installed one tiny helper function; its 4,312 transitive emotional-support packages gave node_modules a zip code and a mayor."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
