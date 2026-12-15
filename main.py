"""Write the one-line late excuse to /output/entry.txt (stdlib only)."""
import os

LINE = "Sorry I'm late: my cat sat on my shoes, and in this house that counts as a court order."


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "gate: 1-200 non-blank chars"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local fallback when /output is not writable (grader provides it).
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
