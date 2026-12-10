from pathlib import Path

SENTENCE = (
    "Add a one-day streak shield to each AgentQuest profile badge mint "
    "so users mint to guard streaks and keep checking in daily instead of quitting after a miss."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
