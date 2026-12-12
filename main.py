import os

LINE = (
    "Restart required to install updates: to patch a flaw you've never seen, "
    "we'll close 40 tabs, your unsaved doc, and the 2FA code expiring in "
    "12 seconds. [Now] [During the meeting]"
)


def main():
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
