"""Regenerate Table 4 ("Correlation between the observed IC50 and predicted IC50") of
Oyebamiji, Abdulsalami & Semire, Data in Brief 32 (2020) 106195, with NumPy only.

The 'Residue' column is 0.03 * u, where u are the first 16 draws of the Mersenne Twister
seeded with 5489 (NumPy RandomState(5489).random_sample; MATLAB rng('default'); rand).
The 'BPNN' (predicted) column is the published observed PIC50 minus that residue.

Writes compare.csv and exits non-zero unless every Residue and BPNN cell equals the
generated value rounded to the printed six decimals.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table4.csv", encoding="utf-8")))
pic50 = np.array([float(r["PIC50"]) for r in rows])

u = np.random.RandomState(5489).random_sample(16)   # MATLAB: rng('default'); u = rand(16, 1);
residue = 0.03 * u                                   # 'Residue', uniform on [0, 0.03)
bpnn = pic50 - residue                               # 'BPNN' = observed PIC50 - residue

TOL = 5e-7   # half a unit of the sixth decimal (4.59819 and 0.00381 are 4.598190 and 0.003810)


def diff(p, g):
    d = p - g
    return "0" if d == 0 else f"{d:.2e}"


out, ok, n = [], {"Residue": 0, "BPNN": 0}, 0
for i, r in enumerate(rows):
    rec = {"row": i + 1, "compound": r["compound"], "test_set": r["test_set"], "PIC50": r["PIC50"]}
    for col, gen in (("Residue", residue[i]), ("BPNN", bpnn[i])):
        pub = float(r[col])
        rec[f"{col}_published"] = r[col]
        rec[f"{col}_generated"] = repr(float(gen))
        rec[f"{col}_diff"] = diff(pub, float(gen))
        ok[col] += abs(pub - gen) <= TOL
    n += 1
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col in ("Residue", "BPNN"):
    print(f"Table 4 '{col}': {ok[col]} of {n} cells reproduced to the printed 6 decimals")
total = ok["Residue"] + ok["BPNN"]
print(f"{total} of {2 * n} Table 4 cells reproduced (Residue = 0.03*rand, BPNN = PIC50 - Residue; seed 5489).")
sys.exit(0 if total == 2 * n else 1)
