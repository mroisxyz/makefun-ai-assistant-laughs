import os

ENTRY = (
    "My assistant hallucinated my dentist appointment into a networking brunch "
    "with Dr. Chen, DDS. I went. He drilled a bagel."
)
LIMIT = 140
ALT = "Asked my AI to unload the dishwasher. It apologised for eight minutes, then suggested mindfulness."

assert ENTRY.strip() and len(ENTRY) <= LIMIT, "entry must be 1..%d characters" % LIMIT


def pick():
    # humor first, originality next: the concrete hallucination payoff beats the generic one
    return ENTRY if ENTRY.strip() else ALT


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = pick().strip()
    assert len(text) <= LIMIT
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
