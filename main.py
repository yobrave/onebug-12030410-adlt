import os
import sys
import json
import pathlib

LIMIT_CHARS = 160
LIMIT_WORDS = 25
RECEIPT = "entry.txt"


def collect():
    spot = pathlib.Path(__file__).resolve().parent / RECEIPT
    return spot.read_text(encoding="utf-8").strip()


def examine(text):
    tally = len(text)
    words = len(text.split())
    issues = []
    if tally < 1:
        issues.append("no sentence found")
    if tally > LIMIT_CHARS:
        issues.append("longer than the ledger allows")
    if words > LIMIT_WORDS:
        issues.append("too many words for one adulthood")
    return tally, words, issues


def ledger(tally, words):
    return {"limit": LIMIT_CHARS, "word_roof": LIMIT_WORDS, "headroom": LIMIT_CHARS - tally - words}


def file_away(text):
    bin_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    bin_dir.mkdir(parents=True, exist_ok=True)
    tab = bin_dir / RECEIPT
    tab.write_bytes(text.encode("utf-8") + b"\n")
    return tab


def run_the_books():
    text = collect()
    tally, words, issues = examine(text)
    if issues:
        print(json.dumps({"verdict": "overdrawn", "issues": issues}))
        return 1
    tab = file_away(text)
    print(json.dumps({"verdict": "settled", "chars": tally, "words": words, "landed": str(tab), "ledger": ledger(tally, words)}))
    return 0


if __name__ == "__main__":
    sys.exit(run_the_books())
