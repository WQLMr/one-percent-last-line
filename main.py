"""Tell My Charger I Loved Her: write one line to /output/entry.txt. Deterministic, no network."""
import os, sys
LINE = "Tell my charger I loved her, delete my 4,000 screenshots, and don't let autocorrect write my obituary — duck, I meant duck."
LIMIT = 160
def main() -> int:
    if not 1 <= len(LINE) <= LIMIT or "\n" in LINE or LINE != LINE.strip():
        print("line invalid", file=sys.stderr); return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as h:
        h.write(LINE + "\n")
    print(f"wrote entry.txt ({len(LINE)} characters)")
    return 0
if __name__ == "__main__":
    sys.exit(main())
