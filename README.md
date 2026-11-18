# Reproducing data in "Dataset on Insilico approaches for 3,4-dihydropyrimidin-2(1H)-one urea derivatives as efficient Staphylococcus aureus inhibitor" with a random number generator

- **What is reproduced.** Both model-output columns of Table 4: all 16 "Residue" values and all
  16 "BPNN" (predicted activity) values, 32 cells to the printed six decimals.
- **Recipe.** Residue = 0.03 × the first 16 `rand` draws of a fresh MATLAB session (Mersenne
  Twister, seed 5489), and BPNN = observed PIC<sub>50</sub> − Residue.
- **What the paper says.** Table 4 is the "Correlation between the observed IC50 and predicted
  IC50", which the text says shows "the effectiveness of the developed model", a
  back-propagation neural network (BPNN) QSAR model built in MATLAB. The paper does not say that
  any value was simulated.
- **Supporting observation.** The fit statistics in the text (R<sup>2</sup> 0.930, MSE 0.005)
  match the 11 points plotted in Fig. 1 (R<sup>2</sup> 0.9306, MSE 0.0055), not Table 4, whose
  predicted values give R<sup>2</sup> 0.9954 and MSE 0.000358 for the same 11 compounds.

## Paper

Oyebamiji A.K., Abdulsalami I.O., Semire B. "Dataset on Insilico approaches for
3,4-dihydropyrimidin-2(1H)-one urea derivatives as efficient Staphylococcus aureus inhibitor."
*Data in Brief* 32 (2020) 106195.
[doi:10.1016/j.dib.2020.106195](https://doi.org/10.1016/j.dib.2020.106195) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC7476855). Received 9 July 2020, accepted
14 August 2020.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table 4

Table 4, "Correlation between the observed IC50 and predicted IC50.", lists 16 compounds (A1–A16)
with three columns: PIC<sub>50</sub> (the observed activity, taken from an earlier study, ref. 1),
BPNN (the model's predicted activity) and Residue. A footnote marks A1, A4, A12, A13 and A16 as
the "Test Set." (`table4.csv`).

What the paper says about these values (section 2, Data description):

- "Table 3 showed the developed QSAR model using the calculated molecular descriptors using back
  propagation neural network (BPNN) via MATLAB software".
- "The calculated correlation coefficient (R2) for the developed QSAR model was 0.930."
- "Therefore, table 4 reveal the effectiveness of the developed model shown in Table 3."
- "correlation between the observed and the predicted inhibition concentration was displayed in
  Fig. 1."

The specification table gives the data format as "Analysed data (Developed, Observed and
Calculated)" and the data accessibility as "The observed and calculated data can be accessed with
the data article". The text contains no mention of simulated, random or synthetic values.

## Finding

All 32 model-output cells of Table 4 are reproduced by these lines, run in a fresh MATLAB session:

```matlab
rng('default')                      % MATLAB's startup state: Mersenne Twister, seed 5489
pic50   = [5.0132 5.0132 4.6020 4.5228 4.2218 4.2596 4.3979 4.1870 ...
           4.3979 4.2218 4.0457 4.0457 4.1870 4.0705 4.6989 4.8239]';   % Table 4 'PIC50' (observed), A1..A16
residue = 0.03 * rand(16, 1);       % Table 4 'Residue'
bpnn    = pic50 - residue;          % Table 4 'BPNN' (predicted)
disp([pic50 bpnn residue])          % the three generated columns of Table 4
```

- **Residue.** Uniform draws on [0, 0.03), stream positions 0–15, in table order A1 to A16. All 16
  are positive (0.002926 to 0.029118).
- **BPNN.** The observed PIC<sub>50</sub> minus the residue. Using the generated residue unrounded
  or rounded to six decimals gives the same printed BPNN, since PIC<sub>50</sub> has four decimals.
- **Training and test set.** One draw sequence covers both sets in table order. The test-set
  compounds (marked \*) are not treated differently.
- **No disclosure.** The paper does not say that the residues or predictions were simulated.

`python replay.py` regenerates both columns with NumPy, writes `compare.csv` and prints:

    32 of 32 Table 4 cells reproduced (Residue = 0.03*rand, BPNN = PIC50 - Residue; seed 5489).

`octave --no-gui --quiet replay.m` runs the MATLAB recipe and prints
`32 of 32 Table 4 cells reproduced in MATLAB/Octave.`

## Published vs generated values

Table 4 of the paper with its own column names. "Generated" is the output of the recipe above
rounded to six decimals; `compare.csv` has the unrounded values and the differences. All 32 pairs
are identical. The paper prints 4.59819 and 0.00381 for A3 because the sixth decimal is 0.
\* Test set.

<table>
  <thead>
    <tr>
      <th rowspan="2">Compound</th>
      <th rowspan="2">PIC<sub>50</sub> (observed)</th>
      <th colspan="2">BPNN</th>
      <th colspan="2">Residue</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">A1*</td><td align="right">5.0132</td><td align="right">4.988758</td><td align="right">4.988758</td><td align="right">0.024442</td><td align="right">0.024442</td></tr>
    <tr><td align="center">A2</td><td align="right">5.0132</td><td align="right">4.986026</td><td align="right">4.986026</td><td align="right">0.027174</td><td align="right">0.027174</td></tr>
    <tr><td align="center">A3</td><td align="right">4.6020</td><td align="right">4.59819</td><td align="right">4.598190</td><td align="right">0.00381</td><td align="right">0.003810</td></tr>
    <tr><td align="center">A4*</td><td align="right">4.5228</td><td align="right">4.495399</td><td align="right">4.495399</td><td align="right">0.027401</td><td align="right">0.027401</td></tr>
    <tr><td align="center">A5</td><td align="right">4.2218</td><td align="right">4.202829</td><td align="right">4.202829</td><td align="right">0.018971</td><td align="right">0.018971</td></tr>
    <tr><td align="center">A6</td><td align="right">4.2596</td><td align="right">4.256674</td><td align="right">4.256674</td><td align="right">0.002926</td><td align="right">0.002926</td></tr>
    <tr><td align="center">A7</td><td align="right">4.3979</td><td align="right">4.389545</td><td align="right">4.389545</td><td align="right">0.008355</td><td align="right">0.008355</td></tr>
    <tr><td align="center">A8</td><td align="right">4.1870</td><td align="right">4.170594</td><td align="right">4.170594</td><td align="right">0.016406</td><td align="right">0.016406</td></tr>
    <tr><td align="center">A9</td><td align="right">4.3979</td><td align="right">4.369175</td><td align="right">4.369175</td><td align="right">0.028725</td><td align="right">0.028725</td></tr>
    <tr><td align="center">A10</td><td align="right">4.2218</td><td align="right">4.192853</td><td align="right">4.192853</td><td align="right">0.028947</td><td align="right">0.028947</td></tr>
    <tr><td align="center">A11</td><td align="right">4.0457</td><td align="right">4.040972</td><td align="right">4.040972</td><td align="right">0.004728</td><td align="right">0.004728</td></tr>
    <tr><td align="center">A12*</td><td align="right">4.0457</td><td align="right">4.016582</td><td align="right">4.016582</td><td align="right">0.029118</td><td align="right">0.029118</td></tr>
    <tr><td align="center">A13*</td><td align="right">4.1870</td><td align="right">4.158285</td><td align="right">4.158285</td><td align="right">0.028715</td><td align="right">0.028715</td></tr>
    <tr><td align="center">A14</td><td align="right">4.0705</td><td align="right">4.055939</td><td align="right">4.055939</td><td align="right">0.014561</td><td align="right">0.014561</td></tr>
    <tr><td align="center">A15</td><td align="right">4.6989</td><td align="right">4.674892</td><td align="right">4.674892</td><td align="right">0.024008</td><td align="right">0.024008</td></tr>
    <tr><td align="center">A16*</td><td align="right">4.8239</td><td align="right">4.819643</td><td align="right">4.819643</td><td align="right">0.004257</td><td align="right">0.004257</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **The residue is the difference of the other two columns.** PIC<sub>50</sub> − BPNN equals the
   printed Residue in 16 of 16 rows, so only one of BPNN and Residue is free.
2. **One-sided residues.** All 16 residues are positive, between 0.002926 and 0.029118 (mean
   0.018284). Every prediction lies below the observed value, for training and test compounds
   alike.
3. **Table 4 does not give the reported fit statistics.** The paper's Table 3 reports R<sup>2</sup>
   0.930, Adj. R<sup>2</sup> 0.860, C.VR<sup>2</sup> 0.999 and MSE 0.005. From Table 4:
   - training set (11): R<sup>2</sup> 0.9954 (1 − SS<sub>res</sub>/SS<sub>tot</sub>), squared
     correlation 0.9989, MSE 0.000358;
   - test set (5): R<sup>2</sup> 0.9955, squared correlation 0.9996, MSE 0.000608;
   - all 16: R<sup>2</sup> 0.9957, squared correlation 0.9990, MSE 0.000436.

   Only the C.VR<sup>2</sup> of 0.999 is numerically equal to a Table 4 figure (the squared
   correlation over all 16, or the training set, rounded).
4. **The reported statistics fit 11 compounds and 5 descriptors.** With n = 11 and k = 5,
   R<sup>2</sup> 0.930 gives Adj. R<sup>2</sup> 0.860 (as printed) and F 13.29; R<sup>2</sup>
   0.9304 gives F 13.37 (printed 13.36). The p-value of F(5, 5) = 13.37 is 0.0064; the paper
   prints "P < 0.0001". Table 4's training R<sup>2</sup> would give F 218.0.
5. **Fig. 1 plots different predictions.** Fig. 1 has 11 markers (the training set),
   digitised from the vector graphics in the PDF (`digitize_fig1.py` → `fig1_points.csv`).
   - The vertical coordinates (axis "Calculated Activity") equal the observed PIC<sub>50</sub> of
     the training compounds, in the order A2 … A15, within 0.0013.
   - The horizontal coordinates (axis "Observed Activity") differ from Table 4's BPNN values by
     −0.064 to +0.163.
   - A least-squares line through the markers is y = 1.000x − 0.003 with R<sup>2</sup> 0.9306,
     and the mean squared difference is 0.0055. The figure prints the trendline label
     y = 1x − 0.0001 and R² = 0.9304; the text reports R<sup>2</sup> 0.930 and MSE 0.005.
   - The same line through Table 4's training rows is y = 0.988x + 0.036, R<sup>2</sup> 0.9989.
6. **The Table 3 equation and the figure.** The Table 3 equation applied to the Table 2
   descriptors gives values from −286.6 to 157.3. It comes within 0.1 of a Table 4 BPNN value in
   1 of 16 rows (A2, 4.920). It reproduces the Fig. 1 horizontal coordinate of A2
   (4.920 vs 4.922) and A3 (4.718 vs 4.719). For A5 it would give 4.365 (figure 4.366) if A5's
   volume were 428.41 rather than the printed 498.41.
7. **Table 5 is not from the same stream.** No six consecutive draws among the first 10,000 of
   the seed-5489 stream map to Table 5's six predicted IC<sub>50</sub> values by any a + b·u
   (best maximum residual 1.508; the printed precision needs 0.005).
8. **Table 2 and Table 4 activities agree.** Table 2's "PIC" equals −(6 − PIC<sub>50</sub>)
   truncated to two decimals in 14 of 16 rows. A1 and A2 are printed −1, where
   6 − PIC<sub>50</sub> = 0.9868.

## Not explained

- **Where the Fig. 1 predictions come from.** The horizontal coordinates are not the Table 4 BPNN
  values, and the Table 3 equation reproduces only two of them (three with the A5 volume
  changed). They may be the output of the model the text describes; that cannot be checked from
  the paper.
- **Table 5 and the other tables.** `rngdetect screen` found no generator for the Table 2
  descriptor columns, the Table 6 docking scores, or PIC<sub>50</sub> and BPNN on their own
  (`screen/out/`). Only PIC<sub>50</sub> − BPNN, which equals the Residue column, is matched.
  Table 5 has too few values for the screen; check 7 covers the seed-5489 stream only.
- **The 0.03 scale.** Why the residues span [0, 0.03) is unknown.

## Open checks

- Ask the authors for the BPNN model output behind Table 4 and Fig. 1.
- The authors' earlier QSAR papers cited as refs. 2 and 4 (Heliyon 2020; Curr. Pharm. Biotechnol.
  2020) use the same BPNN-in-MATLAB approach. Their observed vs predicted tables were not
  checked here.
- The supplementary files (SI and SII, docking interaction images per the text) were not
  examined.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
published cell is reproduced.

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

## Technical notes

- MATLAB's `rand` after `rng('default')` is bit-identical to NumPy's
  `RandomState(5489).random_sample()`. Octave reproduces it after loading
  `mt19937_seed5489_state.txt` (624 state words, then 1).
- The residues are the stream's first 16 draws (positions 0–15), with no earlier draws.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 4, column 'Residue' | `np.random.seed(5489)`, then `0 + 0.03 * np.random.random_sample(16)` | `rng('default')`, then `0 + 0.03 * rand(16, 1)` | 0–15 | 16 of 16 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table4.csv` | Table 4 as published (compound, test-set flag, PIC50, BPNN, Residue) |
| `table2.csv`, `table5.csv` | Table 2 descriptors and Table 5 predicted IC50, as published |
| `replay.py` | regenerates Residue and BPNN with NumPy and compares every cell; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | consistency checks: residues, fit statistics, Fig. 1, Table 3 equation, Table 5 |
| `digitize_fig1.py`, `fig1_points.csv` | Fig. 1 marker positions read from the article PDF (needs `sources/` and poppler) |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `screen/` | the columns screened with `rngdetect screen` and its output (`screen/out/`) |
| `sources/` | the article PDF from the PMC Open Access bucket; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

    pip install -r requirements.txt
    python replay.py
    python checks.py
    octave --no-gui --quiet replay.m
    cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m

**Funding stated** (Funding). "This research received no external funding."
