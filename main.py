import os

# Writability guard: make sure the output directory exists and is writable;
# if not, fall back to the current working directory.
_out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(_out_dir, exist_ok=True)
    with open(os.path.join(_out_dir, ".writability-probe"), "w") as _probe:
        _probe.write("ok")
    os.remove(os.path.join(_out_dir, ".writability-probe"))
except OSError:
    os.environ["MAKEFUN_OUTPUT_DIR"] = os.getcwd()

ENTRY_TEXT = "u up? the ice maker just dropped cubes for nobody and i need you to know it scared me too"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
