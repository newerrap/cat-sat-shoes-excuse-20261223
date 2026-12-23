"""cat-sat-shoes-excuse-20261223 entry.

Writes one funny, specific, one-line excuse to /output/entry.txt, per
competition.yaml: UTF-8 text, 1-159 characters, not only whitespace.
"""
import os

EXCUSE = (
    "Late: my cat is lying on my shoes, warm and unblinking, filing a "
    "counter-offer to last night's no-sitting-on-shoes treaty."
)


def main() -> None:
    text = EXCUSE.strip()
    assert text, "excuse must not be empty"
    assert 1 <= len(text) <= 159, f"length {len(text)} out of bounds"
    assert "\n" not in text, "must be a single line"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {len(text)} chars to {out_path}")
    print(text)


if __name__ == "__main__":
    main()
