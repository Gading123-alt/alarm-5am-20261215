"""Write the 5 A.M. alarm clock text to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "5:00. You unplugged me at 11:47 and whispered 'goodnight.' "
    "I run on batteries and spite."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.endswith(".") and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
