# One-sentence restaurant review of the Moon: a critic blames short portions on lunar gravity.
import os

ENTRY = (
    "The ribeye looked huge but weighed a sixth of what I was billed for, and the waiter, "
    "drifting toward the ceiling, swore it was the gravity, not the kitchen: two stars, "
    "not worth the three-day flight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
