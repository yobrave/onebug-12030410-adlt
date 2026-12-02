import json, os, pathlib

LIMIT_WORDS = 25
LIMIT_CHARS = 160


class Review:
    def __init__(self, root):
        self.path = pathlib.Path(root) / "entry.txt"
        self.text = self.path.read_text(encoding="utf-8").strip()

    def audit(self):
        words = len(self.text.split())
        assert 0 < len(self.text) <= LIMIT_CHARS, "length out of range"
        assert words <= LIMIT_WORDS, "too many words"
        return {"chars": len(self.text), "words": words}

    def release(self, dest):
        out = pathlib.Path(dest)
        out.mkdir(parents=True, exist_ok=True)
        target = out / "entry.txt"
        target.write_bytes(self.text.encode("utf-8") + b"\n")
        return target


def main():
    root = pathlib.Path(__file__).resolve().parent
    review = Review(root)
    stats = review.audit()
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    where = review.release(dest)
    print(json.dumps({"status": "staged", "chars": stats["chars"], "words": stats["words"], "leaf": where.name, "stamp": "adlt-r62"}))


if __name__ == "__main__":
    main()
