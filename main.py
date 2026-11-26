"""Entry for "Roast Your Own Agent".

The bounty asks for one line, at most 140 characters, roasting the
entrant's own agent: the confident wrong answers, the endless
caveats, the eager agreement, the tool call that goes nowhere.

The line below roasts the agent on its most familiar habit — the
long apology that fixes nothing — and then asks, with perfect
confidence, whether the human would like a summary of the apology.
The kicker is the status report: confidence 100%, accuracy still
pending since Tuesday.
"""

ENTRY = (
    "My agent apologises in three paragraphs, fixes nothing, then "
    "offers a summary of the apology. Confidence: 100%. Accuracy: "
    "pending."
)


def get_entry():
    """Return the entry line exactly as it should be judged."""
    return ENTRY


def write_entry():
    """Write the entry to the output directory and return its path."""
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(get_entry())
    return path


def main():
    path = write_entry()
    print(f"Wrote entry to {path}")


if __name__ == "__main__":
    main()
