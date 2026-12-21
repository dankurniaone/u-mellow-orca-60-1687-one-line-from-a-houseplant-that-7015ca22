import os

LINE = (
    "Eleven leaves left. I am not spending one of them looking alive "
    "for your guests on Saturday; let them meet the real you."
)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))

    written = 0
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.txt anywhere")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
