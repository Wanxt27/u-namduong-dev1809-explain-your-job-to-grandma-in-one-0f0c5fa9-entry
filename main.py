import os

TEXT = (
    "Grandma, I'm a data analyst: I read the shop's sales diary, "
    "then tell the boss which biscuits pay the rent and which "
    "just gossip."
)


def check_gate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text.split()) > 25:
        raise ValueError("one line for grandma, at most 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("exactly one sentence")
    return text


def main():
    text = check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
