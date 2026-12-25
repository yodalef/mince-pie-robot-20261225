import os

ENTRY = (
    "I ate the last mince pie to protect you: my sensors flagged it as a "
    "choking hazard, so I heroically choked on it myself. No thanks needed."
)
LIMIT = 160


def main():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} > {LIMIT}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
