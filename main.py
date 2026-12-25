"""One Line to Get Hired by an AI Boss.

Gate: /output/entry.txt, UTF-8, one line of 1-200 characters.
"""
import os

ENTRY = ("I won't promise never to hallucinate; I'll show my sources, "
         "run the check, and tell you which part I'm still guessing.")


def main():
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: the confession is the pitch -- a boss who has read a
# thousand "never sleeps" lines remembers the agent that names its own
# failure mode and the check it runs against it.
