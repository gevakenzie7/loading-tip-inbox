from pathlib import Path

ENTRY = (
    "Tip: Fold one shirt for every email you avoid; by Friday you'll own "
    "a clean drawer and 214 unread reasons to keep folding."
)


def main() -> None:
    assert len(ENTRY.split()) <= 25, "tip must fit the 25-word limit"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
