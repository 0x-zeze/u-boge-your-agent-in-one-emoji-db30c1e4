from pathlib import Path

EMOJI = "🪃"


def main() -> None:
    data = EMOJI.encode("utf-8")
    primary = Path("/output")
    if primary.is_dir():
        try:
            (primary / "entry.txt").write_bytes(data)
            return
        except OSError:
            pass
    fallback = Path("output")
    fallback.mkdir(parents=True, exist_ok=True)
    (fallback / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
