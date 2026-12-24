"""A guilty dog beside a ruined Christmas dinner: writes the picture to /output/entry.png."""
import shutil
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "dog.jpg"
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.png"
    assert source.stat().st_size <= 1024 * 1024, "picture over the 1 MiB gate"
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({dest.stat().st_size} bytes) — the dog saw nothing")


if __name__ == "__main__":
    main()
