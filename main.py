#!/usr/bin/env python3
"""Write an original poem about an unsent message to /output/entry.txt."""

import os

# The glove stays in sight long after the number stops belonging to her.
POEM = """Wrong Number

I found your left glove in the car door,
green wool, thumb worn to a shine.
I typed, Are you missing this?
before I remembered the new number,
the instructor in Leeds who answered,
Sorry, love. Not hers anymore.

Still, the old thread held your name
above three winters of weather,
directions to the hospital, the photo
of your father asleep, mouth open,
a paper crown slipped to one ear.

I should have sent the glove by post.
Instead I kept it on the dashboard,
where it curled in the sun like a hand
learning, slowly, not to wave.

What I never sent was smaller:
Come back and get it yourself.
"""


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(POEM)
    except OSError:
        # Local QA fallback when /output is not writable.
        local_path = os.path.join(os.getcwd(), "entry.txt")
        with open(local_path, "w", encoding="utf-8") as handle:
            handle.write(POEM)


if __name__ == "__main__":
    main()
