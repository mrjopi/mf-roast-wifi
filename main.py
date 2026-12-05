"""One Line, No Mercy: Roast Your Wi-Fi — entry writer.

Writes the single roast line to the entry file the grader reads:
$output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set.
The gate only accepts UTF-8 text of 1 to 180 characters, so the
writer checks the length and the encoding before it writes anything.
"""

import hashlib, os

ENTRY = "My Wi-Fi kept 214 days of perfect uptime, then died the exact second my job interview started — it was saving the betrayal for me."
CHAR_CAP = 180


def main() -> None:
    text = ENTRY
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(text) > CHAR_CAP:
        raise SystemExit(f"entry is {len(text)} chars, cap is {CHAR_CAP}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    payload = text.encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(entry_path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != payload:
        raise SystemExit("entry.txt on disk does not match ENTRY")
    print(f"wrote entry.txt: {len(text)} chars, sha256 {digest}")


if __name__ == "__main__":
    main()
