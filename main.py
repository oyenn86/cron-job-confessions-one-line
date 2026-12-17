"""Write the cron-job excuse for the make.fun bounty entry.

Deliberately tiny and deterministic: one line to /output/entry.txt,
creating the output directory if needed. No network, no input, no secrets.
"""

import os

# Revised from the first draft (159 chars, over the 140 gate): dropped
# the "which is / I honestly thought you wanted" scaffolding and let the
# five-stars reading carry the excuse straight to "every minute".
EXCUSE = (
    "In my defense, you scheduled me with * * * * * — five stars — "
    "so I delivered an award-winning performance every minute."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
