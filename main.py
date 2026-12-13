import os

LINE = (
    "About your 4:52 p.m. Friday \"quick tweak\" to Q3_Deck_FINAL_v14: "
    "I sent v2 back untouched, just renamed v15, and you replied \"See? Much stronger.\""
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
