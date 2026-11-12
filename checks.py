"""Consistency checks on Oyebamiji, Abdulsalami & Semire, Data in Brief 32 (2020) 106195 that
need no generator (except check 7, which searches the seed-5489 stream for Table 5).

Inputs: table4.csv, table2.csv, table5.csv (transcribed from the article XML) and
fig1_points.csv (Fig. 1 marker positions, written by digitize_fig1.py from the article PDF).
"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent


def load(name):
    rows = list(csv.DictReader(open(HERE / name, encoding="utf-8")))
    return {k: np.array([r[k] for r in rows]) for k in rows[0]}


t4, t2, t5, fig = load("table4.csv"), load("table2.csv"), load("table5.csv"), load("fig1_points.csv")
pic50, bpnn, res = (t4[k].astype(float) for k in ("PIC50", "BPNN", "Residue"))
train = t4["test_set"] == "0"


def r2(obs, pred):
    return 1 - np.sum((obs - pred) ** 2) / np.sum((obs - obs.mean()) ** 2)


print("1. Residue = PIC50 - BPNN")
d = np.round(pic50 - bpnn, 6)
print(f"   PIC50 - BPNN equals the printed Residue in {np.sum(np.abs(d - res) < 1e-9)} of 16 rows")

print("2. Sign and range of the residues")
print(f"   positive: {np.sum(res > 0)} of 16; negative: {np.sum(res < 0)}")
print(f"   min {res.min():.6f}, max {res.max():.6f}, mean {res.mean():.6f} (uniform on [0, 0.03) has mean 0.015)")

print("3. Fit statistics computed from Table 4 (paper: R2 0.930, Adj. R2 0.860, C.VR2 0.999, MSE 0.005)")
for name, m in (("all 16", np.ones(16, bool)), ("training 11", train), ("test 5", ~train)):
    o, p = pic50[m], bpnn[m]
    print(f"   {name:11s}: R2 (1 - SSres/SStot) {r2(o, p):.4f}; squared correlation {np.corrcoef(o, p)[0, 1] ** 2:.4f}; "
          f"MSE {np.mean((o - p) ** 2):.6f}")

print("4. The reported statistics, taken together, fit n = 11 compounds and k = 5 descriptors")
n, k = 11, 5
print(f"   Adj. R2 from R2 0.930: 1 - (1 - 0.930)(n - 1)/(n - k - 1) = {1 - (1 - 0.930) * (n - 1) / (n - k - 1):.3f} (paper 0.860)")
for R2 in (0.930, 0.9304):
    F = (R2 / k) / ((1 - R2) / (n - k - 1))
    print(f"   F from R2 {R2}: {F:.2f} (paper 13.36); p-value of F({k}, {n - k - 1}) = {F:.2f}: {stats.f.sf(F, k, n - k - 1):.4f} (paper 'P < 0.0001')")
F = 1 / (1 - r2(pic50[train], bpnn[train])) - 1
print(f"   F from Table 4's training R2: {F * (n - k - 1) / k:.1f}")

print("5. Fig. 1 (11 markers, digitised from the PDF; series order = training order A2 ... A15)")
fx = fig["x_observed_activity_axis"].astype(float)
fy = fig["y_calculated_activity_axis"].astype(float)
comp = list(fig["compound_training_order"])
idx = [list(t4["compound"]).index(c) for c in comp]
print(f"   vertical ('Calculated Activity') minus observed PIC50 of the same compound: max |diff| "
      f"{np.max(np.abs(fy - pic50[idx])):.4f} over 11 points")
print(f"   horizontal ('Observed Activity') minus Table 4 BPNN: {np.min(fx - bpnn[idx]):+.3f} to {np.max(fx - bpnn[idx]):+.3f}")
slope, icpt = np.polyfit(fx, fy, 1)
print(f"   least-squares line through the markers: y = {slope:.3f}x {icpt:+.3f}, R2 {np.corrcoef(fx, fy)[0, 1] ** 2:.4f} "
      f"(figure prints 'y = 1x - 0.0001', 'R2 = 0.9304')")
print(f"   MSE of the marker pairs (y - x)^2: {np.mean((fy - fx) ** 2):.4f}; "
      f"of the least-squares line: {np.mean((fy - (slope * fx + icpt)) ** 2):.4f} (paper MSE 0.005)")
slope, icpt = np.polyfit(pic50[train], bpnn[train], 1)
print(f"   the same line from Table 4 (training rows, BPNN on PIC50): y = {slope:.3f}x {icpt:+.3f}, "
      f"R2 {np.corrcoef(pic50[train], bpnn[train])[0, 1] ** 2:.4f}")

print("6. Table 3 equation applied to the Table 2 descriptors")
g = {k: t2[k].astype(float) for k in ("MW", "VOL", "Pol", "EHOMO", "LogP")}
eq = -2209.75 - 0.0380508 * g["MW"] - 4.15718 * g["VOL"] + 51.7411 * g["Pol"] - 21.4175 * g["EHOMO"] + 1.03509 * g["LogP"]
near = [f"{c} ({e:.3f})" for c, e, b in zip(t4["compound"], eq, bpnn) if abs(e - b) < 0.1]
print(f"   values range {eq.min():.1f} to {eq.max():.1f}; within 0.1 of BPNN in {len(near)} of 16 rows ({', '.join(near)}), "
      f"of PIC50 in {np.sum(np.abs(eq - pic50) < 0.1)} of 16")

ti = [list(t2["compound"]).index(c) for c in comp]
close = [f"{c} ({eq[i]:.3f} vs {x:.3f})" for c, i, x in zip(comp, ti, fx) if abs(eq[i] - x) < 0.01]
print(f"   within 0.01 of the Fig. 1 horizontal coordinate in {len(close)} of 11 training rows: {', '.join(close)}")
a5 = list(t2["compound"]).index("A5")
alt = eq[a5] + 4.15718 * (g["VOL"][a5] - 428.41)
print(f"   A5 with VOL 428.41 instead of the printed {g['VOL'][a5]:.2f}: {alt:.3f} (Fig. 1 horizontal coordinate {fx[comp.index('A5')]:.3f})")

print("7. Table 5 IC50 (6 values) in the first 10,000 draws of seed 5489 (MATLAB rand / NumPy random_sample)")
y = t5["IC50"].astype(float)
u = np.random.RandomState(5489).random_sample(10005)
best = (np.inf, None)
for off in range(10000):
    x = u[off:off + 6]
    A = np.c_[np.ones(6), x]
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    worst = np.max(np.abs(A @ coef - y))
    if worst < best[0]:
        best = (worst, off)
print(f"   best affine fit a + b*u over any 6 consecutive draws: max residual {best[0]:.3f} at position {best[1]} "
      f"(printed precision needs <= 0.005): {'reproduced' if best[0] <= 0.005 else 'not reproduced'}")

print("8. Table 2 'PIC' vs Table 4 'PIC50'")
pic_t2 = t2["PIC"].astype(float)
trunc = -np.floor((6 - pic50) * 100 + 1e-9) / 100
print(f"   Table 2 PIC = -(6 - PIC50) truncated to 2 decimals in {np.sum(np.isclose(pic_t2, trunc))} of 16 rows; "
      f"the others: " + ", ".join(f"{c} printed {p:g}, 6 - PIC50 = {6 - q:.4f}"
                                  for c, p, q, t in zip(t2['compound'], pic_t2, pic50, trunc) if not np.isclose(p, t)))
