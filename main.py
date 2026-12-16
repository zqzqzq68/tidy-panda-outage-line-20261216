"""Write the single 3 A.M. outage status line to /output/entry.txt."""

import os

LINE = (
    "Production is down and we're on it—engineers awake, coffee deployed, "
    "next update in 15 minutes; please save the panic for the postmortem."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
