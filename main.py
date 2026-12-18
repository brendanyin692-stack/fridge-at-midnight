from pathlib import Path


def main() -> None:
    line = "At midnight, I'll stare into an open fridge for six minutes because waiting ninety seconds for the microwave is an insult to my schedule."
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(f"{line}\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
