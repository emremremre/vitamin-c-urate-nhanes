"""Run every analysis of the paper again and compare the results with the stored ones.

Usage (from the package folder, after download.py):
    python reproduce.py

1. Each script in STEPS is run and its output is written to run/.
2. The new output is compared line by line with the stored output in outputs/.
3. The numbers printed in the paper (paper_numbers.csv) are looked up in the new output.

It takes a few minutes. The exit code is 0 only if everything agrees.
"""
import csv
import difflib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(HERE, "run")

# output name, script and arguments
STEPS = [
    ("sonuc_kesif.txt", "kod/analiz.py veri kesif"),
    ("sonuc_tekrar.txt", "kod/analiz.py veri tekrar"),
    ("sonuc_tablo1.txt", "kod/tablo1.py veri"),
    ("sonuc_h3.txt", "kod/analiz_h3.py veri"),
    ("sonuc_h4.txt", "kod/analiz_h4.py veri"),
    ("sonuc_h5.txt", "kod/analiz_h5.py veri"),
    ("sonuc_artefakt.txt", "kod/analiz_artefakt.py veri run"),
    ("sonuc_h6.txt", "kod/analiz_h6.py veri"),
    ("sonuc_nhanes3_gercek.txt", "kod/analiz_nhanes3.py gercek"),
    ("sonuc_nhanes3_ham.txt", "denetim_nhanes3/ham_sayilar.py"),
    ("sonuc_nhanes3_denetim.txt", "denetim_nhanes3/bagimsiz_denetim.py"),
    ("sonuc_esnek_yas_bmi.txt", "kod/esnek_yas_bmi.py veri"),
    ("three_samples.txt", "kod/compare_three_samples.py"),
    ("sonuc_saglik_ornek.txt", "kod/analiz_saglik.py ornek"),
    ("sonuc_saglik_gercek.txt", "kod/analiz_saglik.py gercek"),
    ("sonuc_saglik_katsayi.txt", "kod/saglik_katsayi.py"),
    ("sonuc_saglik_bagimsiz.txt", "kod/saglik_bagimsiz.py"),
]
# tables written by the scripts themselves: new file -> stored file
TABLES = [("run/dilimler.csv", "outputs/dilimler.csv"), ("sekil/dilimler_nhanes3.csv", "outputs/dilimler_nhanes3.csv")]
HEADER = re.compile(r"^(# |[A-Z][a-z]{2} [A-Z][a-z]{2} +\d+ )")  # date and registration lines of the first run
NUMBER = re.compile(r"(?<![\w.])[+-]?\d+(?:\.\d+)?")


def lines(path):
    with open(path, encoding="utf-8") as f:
        return [s.rstrip() for s in f if s.strip() and not HEADER.match(s)]


def compare(name, new, stored):
    a, b = lines(os.path.join(HERE, stored)), lines(os.path.join(HERE, new))
    if a == b:
        print(f"  same       {name}")
        return True
    print(f"  DIFFERENT  {name}")
    print("\n".join("      " + s for s in list(difflib.unified_diff(a, b, "stored", "new", lineterm="", n=0))[:12]))
    return False


def check_paper():
    good = bad = 0
    with open(os.path.join(HERE, "paper_numbers.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            found = [s for s in lines(os.path.join(RUN, row["file"])) if row["line_contains"] in s]
            which = int(row["occurrence"]) - 1
            want = row["paper"].split()
            if which >= len(found):
                bad += 1
                print(f"  NOT FOUND  {row['where']}: {row['line_contains']}")
                continue
            rest = found[which].split(row["line_contains"], 1)[1].replace("%95 GA", "").replace("95% CI", "")
            have = NUMBER.findall(rest)[int(row["skip"]):][:len(want)]
            ok = len(have) == len(want)
            for w, h in zip(want, have):
                digits = len(w.split(".")[1]) if "." in w else 0
                stored = len(h.split(".")[1]) if "." in h else 0
                ok &= abs(float(w) - float(h)) <= 0.5 * 10 ** -digits + (0.5 * 10 ** -stored if stored > digits else 0) + 1e-9
            good, bad = good + ok, bad + (not ok)
            if not ok:
                print(f"  DISAGREES  {row['where']}: paper {' '.join(want)}, output {' '.join(have)}")
    print(f"  {good} of {good + bad} entries agree with the output")
    return bad == 0


def main():
    for folder in ("run", "sekil"):
        os.makedirs(os.path.join(HERE, folder), exist_ok=True)
    ok = True
    print("Running the analyses")
    for name, command in STEPS:
        result = subprocess.run([sys.executable, "-I", *command.split()], cwd=HERE, capture_output=True)
        with open(os.path.join(RUN, name), "wb") as f:
            f.write(result.stdout.replace(b"\r\n", b"\n"))
        if result.returncode:
            ok = False
            print(f"  FAILED     {command}\n{result.stderr.decode('utf-8', 'replace')[-1500:]}")
        else:
            ok &= compare(name, f"run/{name}", f"outputs/{name}")
    print("Tables behind the figures")
    for new, stored in TABLES:
        ok &= compare(os.path.basename(stored), new, stored)
    print("Numbers printed in the paper")
    ok &= check_paper()
    print("RESULT: everything agrees" if ok else "RESULT: there are differences, see above")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
