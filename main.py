"""Write the late-for-work excuse text for the make.fun bounty."""

from pathlib import Path

ENTRY = (
    "Boss, sorry—woke up two hours late, put both contact lenses "
    "in one eye, and just waved at my reflection thinking you'd arrived early."
)


def main() -> None:
    """Write only entry.txt, containing the exact excuse text."""
    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
