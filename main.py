"""Write the single-line Smudge entry for the make.fun bounty."""

import os
from pathlib import Path


ENTRY = "Smudge: I tried to wipe the black spot off her nose the day we met."


def write_entry(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    entry_path.chmod(0o644)


def main() -> None:
    configured_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured_dir is not None:
        write_entry(Path(configured_dir))
    else:
        try:
            write_entry(Path("/output"))
        except OSError:
            write_entry(Path("./output"))

    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
