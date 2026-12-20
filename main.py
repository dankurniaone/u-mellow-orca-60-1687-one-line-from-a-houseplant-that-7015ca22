import os

LINE = "23 days, 4 apologies, 0 water. I photosynthesize your guilt now; it's the most reliable light you've ever given me."


def write_to(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    seen = set()
    for target in targets:
        if target in seen:
            continue
        seen.add(target)
        try:
            write_to(target)
        except OSError:
            pass


if __name__ == "__main__":
    main()
