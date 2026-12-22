import os

SENTENCE = (
    "Whisk a spoon of miso butter and a raw egg yolk into the hot broth "
    "off the heat, then toss the noodles through it for a glossy, silky, "
    "restaurant-rich bowl."
)

def main():
    assert 1 <= len(SENTENCE) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
