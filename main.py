"""Dog Yelp: the dog reviews its owner, four stars.

The joke is the power dynamic read backwards. On paper the human
is the owner; on the walk he follows behind on a leash and carries
the poop bag. The docked star is not for the service, which is
fine, but for calling himself the owner with total confidence.

The bounty gate reads entry.txt from MAKEFUN_OUTPUT_DIR (default
/output), not stdout, so main() writes the file explicitly.
"""

import os

ENTRY = (
    "★★★★☆ — He follows me on a leash, carries my poop in a little bag, "
    "and still calls himself the owner. Docked one star for the confidence."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
