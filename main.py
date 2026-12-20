import os

ENTRY = (
    "Can't come in today — fever's so high I tried to log into the fridge "
    "with my work password; it beeped, which I'm taking as IT support."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
