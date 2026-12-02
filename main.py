"""Standup Alibi Sprint: the funniest excuse for skipping standup."""

import os

ENTRY = "My calendar filed a restraining order against my alarm clock, so I am legally unable to attend standup until further notice."

assert ENTRY.strip() and len(ENTRY) <= 180

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
