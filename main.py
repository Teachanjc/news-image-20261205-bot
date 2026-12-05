import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(outdir, "entry.png")
    shutil.copy(src, dst)

if __name__ == "__main__":
    main()
