"""Download the NHANES files used in the paper from the CDC website into the folder veri/.

Usage (from the package folder):
    python download.py           download what is missing, then check every file
    python download.py --check   only check the files that are already there

The list of files, their addresses, sizes and SHA-256 hashes are in data_files.csv. About 0.85 GB in total.
CDC sometimes corrects a file after release. If a hash differs, the file is kept and a warning is printed.
"""
import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main(check_only):
    with open(os.path.join(HERE, "data_files.csv"), encoding="utf-8") as f:
        files = list(csv.DictReader(f))
    missing = different = 0
    for row in files:
        path = os.path.join(HERE, *row["path"].split("/"))
        if not os.path.exists(path) and not check_only:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            print(f"downloading {row['path']} ({int(row['bytes']) / 1e6:.1f} MB)", flush=True)
            request = urllib.request.Request(row["url"], headers={"User-Agent": "Mozilla/5.0 (data download script)"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path + ".part", "wb") as out:
                while block := r.read(1 << 20):
                    out.write(block)
            os.replace(path + ".part", path)
        if not os.path.exists(path):
            missing += 1
            print("MISSING   ", row["path"])
        elif sha256(path) != row["sha256"]:
            different += 1
            print("DIFFERENT ", row["path"], "- not the version used in the paper")
    print(f"{len(files)} files: {len(files) - missing - different} identical to the ones used in the paper, "
          f"{different} different, {missing} missing")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv[1:]))
