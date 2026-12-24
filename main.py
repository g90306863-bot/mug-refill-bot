import os

ENTRY = "3 PM. I'm empty, your calendar isn't, and that 4 PM meeting isn't cancelling itself. Refill me; I'll bring the morale."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
