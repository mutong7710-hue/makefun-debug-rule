from pathlib import Path

RULE = (
    "Change one thing at a time, and when the bug vanishes, undo your "
    "last change to prove it was the cause - not the three before it."
)


def emit():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    emit()
