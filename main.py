import os

ENTRY = "Sorry I'm late, I was trapped in my own hoodie for eleven minutes and refused to call for help out of principle."


def main() -> None:
    assert 0 < len(ENTRY) <= 200, f"entry length {len(ENTRY)} exceeds limit"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
