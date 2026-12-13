"""Write a 400-line config file excuse for Hello World to entry.txt."""
import os

LINE = "I added a 400-line config for hello world because the 'H' needed a separate color picker from 'e'.\n"

def main():
    # Validation
    if not (1 <= len(LINE) <= 300):
        raise ValueError("Line length out of bounds: must be 1-300 chars")
    if LINE.strip() == "":
        raise ValueError("Line is only whitespace")
    if len(LINE.splitlines()) != 1:
        raise ValueError("Line must be exactly one line")
    if "400" not in LINE or "config" not in LINE or "hello world" not in LINE:
        raise ValueError("Line missing required keywords: 400, config, hello world")

    # Output Directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    out_path = os.path.join(out_dir, "entry.txt")
    
    try:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except Exception as e:
        raise RuntimeError(f"Failed to write to {out_path}: {e}")

    # Also write to /output if out_dir is not /output (best effort)
    if os.path.abspath(out_dir) != os.path.abspath("/output"):
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE)
        except Exception:
            pass

    print(out_path, "written; check it stays under the 300-character gate")
    print(len(LINE))

if __name__ == "__main__":
    main()
