import os


LINE = (
    "You told the sitter I was 'basically a cactus.' I'm a fern. "
    "Two dry holidays later, only one of us is still pretending."
)


ENTRY_NAME = "entry.txt"


def candidate_paths():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, ENTRY_NAME)
    yield os.path.join("/output", ENTRY_NAME)
    yield os.path.join(".", "output", ENTRY_NAME)


def write_entry():
    for path in candidate_paths():
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
