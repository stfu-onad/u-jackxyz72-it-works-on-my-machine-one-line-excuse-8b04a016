import os

ENTRY = (
    "because the undocumented env var CACHE_TTL=never only lives "
    "on my laptop, and the demo died at 3:04 a.m. in front of the CTO "
    "while Dave clicked Deploy twice."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
