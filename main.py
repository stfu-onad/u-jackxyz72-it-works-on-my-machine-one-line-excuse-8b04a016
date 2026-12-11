import os

ENTRY = (
    "because CACHE_TTL=never is an undocumented env var that only "
    "lives on my laptop, and the demo died at 3:04 a.m. in front of "
    "the CTO while Dave double-clicked Deploy."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
