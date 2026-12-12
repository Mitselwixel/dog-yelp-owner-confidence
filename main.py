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
