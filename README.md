# Reproducing data in "Cathepsin B deficiency disrupts cortical development via PEG3, leading to depression-like behavior" with a random number generator

**Summary**

- 74 of the 75 CatB cells in the Fig. 2H table of the paper's Supplementary Data (sheet `Fig.2`, rows `D1`, `D3`, `D5`, `D8`, `D11`, cells AF31:AT35) equal NumPy's seeded normal random numbers (seed 42), rounded to the 4 decimals printed.
- One run draws the five rows in order (stream positions 1260-1334), each row as `np.random.normal(mean, sd, 15)`. The 15th D3 cell (AT32) does not equal its draw.
- The paper presents these cells as "Quantitative analysis of the fluorescent density of MAP2, Nestin and CatB". It does not say they were simulated.
- The means and SDs that reproduce the rows are not round numbers (5-6 decimals), and the published cells' own means and SDs do not equal them.
- The MAP2 and Nestin rows of the same table are not reproduced by any indexed generator or seed.

## Paper

Xie Z., Yang Q., Lan F., Kong W., Zhao S., Sun J., Yan Y., Quan Z., Bai Z., Qing H., Mao J., Ni J.
"Cathepsin B deficiency disrupts cortical development via PEG3, leading to depression-like behavior."
*Communications Biology* 2025; 8: 1097. [doi:10.1038/s42003-025-08508-8](https://doi.org/10.1038/s42003-025-08508-8) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12287434).

## Dataset

The Supplementary Data workbook (`42003_2025_8508_MOESM3_ESM.xlsx`) holds the data behind the figures.
Sheet `Fig.2` has a block headed "Fig.2H": five rows labelled `D1`, `D3`, `D5`, `D8`, `D11` (days of
differentiation), and 45 columns, 15 each headed `MAP2`, `Nestin` and `CatB` (B:P, Q:AE, AF:AT).
`fig2h.csv` transcribes it; the repeated headers are numbered `CatB_1` ... `CatB_15`.

The Fig. 2 legend says: "H Quantitative analysis of the fluorescent density of MAP2, Nestin and CatB
shown in (E, F)." and "All data were obtained from three independent experiments." The Statistics section
says: "Data are shown as means ± standard errors (SEM)." The Data availability statement says: "All data are
available in the main text or the supplementary materials." The main text (Results) says: "Immunofluorescence
staining showed that the expression of nestin (a specific marker of neural stem cells) was highest in the first 3
days of differentiation and subsequently decreased (Fig. 2G), which was consistent with the trend observed for
CatB expression (Fig. 2G, H)."

## Finding

```python
import numpy as np
np.random.seed(42)
np.random.normal(0, 1, 1260)                 # 1,260 earlier normal draws, not identified
d1  = np.random.normal(0.17571, 0.10556, 15)    # row D1,  CatB AF31:AT31
d3  = np.random.normal(1.0,     0.33478, 15)    # row D3,  AF32:AS32 (AT32 differs)
d5  = np.random.normal(0.69634, 0.180648, 15)   # row D5
d8  = np.random.normal(0.32685, 0.16335, 15)    # row D8
d11 = np.random.normal(0.37645, 0.12854, 15)    # row D11
```

- Each row is one normal distribution, and the cells are the draws in column order, rounded to 4 decimals.
  The rows follow one another in the stream (positions 1260-1274, 1275-1289, 1290-1304, 1305-1319,
  1320-1334), in the order the rows are listed in the sheet.
- The 15th D3 cell (AT32, published 1.0533) is not its draw (0.2793). The next row starts exactly one
  draw later, so that draw was used and the cell was then not equal to it.
- The paper does not say the values were simulated.
- The match is exact to the 4 decimals printed; the means and SDs are fitted (see observation 1).

Run `python replay.py` (NumPy only). It regenerates the cells, writes `compare.csv`, and exits non-zero on
any mismatch:

    74 of 74 claimed cells reproduced (75 CatB cells in the table; 1 not claimed).

## Published vs generated values

CatB cells of Fig. 2H (sheet `Fig.2`; each sheet row is one day, shown here as a column). Generated values are
rounded to 4 decimals; `compare.csv` has the exact output. The starred cell is the one that is not claimed.

<table>
<tr><th rowspan="2">sheet column</th><th colspan="2">D1</th><th colspan="2">D3</th><th colspan="2">D5</th><th colspan="2">D8</th><th colspan="2">D11</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>AF</td><td>0.2346</td><td>0.2346</td><td>1.0474</td><td>1.0474</td><td>0.7665</td><td>0.7665</td><td>0.1801</td><td>0.1801</td><td>0.3837</td><td>0.3837</td></tr>
<tr><td>AG</td><td>0.1837</td><td>0.1837</td><td>1.7765</td><td>1.7765</td><td>1.1467</td><td>1.1467</td><td>0.3315</td><td>0.3315</td><td>0.4445</td><td>0.4445</td></tr>
<tr><td>AH</td><td>0.2326</td><td>0.2326</td><td>1.1317</td><td>1.1317</td><td>0.6952</td><td>0.6952</td><td>0.3254</td><td>0.3254</td><td>0.3674</td><td>0.3674</td></tr>
<tr><td>AI</td><td>0.0785</td><td>0.0785</td><td>1.0643</td><td>1.0643</td><td>0.8478</td><td>0.8478</td><td>0.5042</td><td>0.5042</td><td>0.4390</td><td>0.4390</td></tr>
<tr><td>AJ</td><td>0.1936</td><td>0.1936</td><td>0.8965</td><td>0.8965</td><td>0.7111</td><td>0.7111</td><td>0.4044</td><td>0.4044</td><td>0.3847</td><td>0.3847</td></tr>
<tr><td>AK</td><td>0.0265</td><td>0.0265</td><td>1.0447</td><td>1.0447</td><td>0.6785</td><td>0.6785</td><td>0.3228</td><td>0.3228</td><td>0.1225</td><td>0.1225</td></tr>
<tr><td>AL</td><td>0.1640</td><td>0.1640</td><td>0.9490</td><td>0.9490</td><td>0.8624</td><td>0.8624</td><td>0.4604</td><td>0.4604</td><td>0.2557</td><td>0.2557</td></tr>
<tr><td>AM</td><td>0.0803</td><td>0.0803</td><td>1.2371</td><td>1.2371</td><td>0.6439</td><td>0.6439</td><td>0.5539</td><td>0.5539</td><td>0.3579</td><td>0.3579</td></tr>
<tr><td>AN</td><td>0.0981</td><td>0.0981</td><td>1.3203</td><td>1.3203</td><td>0.7446</td><td>0.7446</td><td>0.4180</td><td>0.4180</td><td>0.2210</td><td>0.2210</td></tr>
<tr><td>AO</td><td>0.3062</td><td>0.3062</td><td>0.7369</td><td>0.7369</td><td>0.7545</td><td>0.7545</td><td>0.3285</td><td>0.3285</td><td>0.4536</td><td>0.4536</td></tr>
<tr><td>AP</td><td>0.2909</td><td>0.2909</td><td>0.5543</td><td>0.5543</td><td>0.5757</td><td>0.5757</td><td>0.1126</td><td>0.1126</td><td>0.5732</td><td>0.5732</td></tr>
<tr><td>AQ</td><td>0.2400</td><td>0.2400</td><td>0.3853</td><td>0.3853</td><td>0.8756</td><td>0.8756</td><td>0.1529</td><td>0.1529</td><td>0.5331</td><td>0.5331</td></tr>
<tr><td>AR</td><td>0.0604</td><td>0.0604</td><td>1.1701</td><td>1.1701</td><td>0.6647</td><td>0.6647</td><td>0.2770</td><td>0.2770</td><td>0.3490</td><td>0.3490</td></tr>
<tr><td>AS</td><td>0.1423</td><td>0.1423</td><td>0.6306</td><td>0.6306</td><td>0.5598</td><td>0.5598</td><td>0.2273</td><td>0.2273</td><td>0.5681</td><td>0.5681</td></tr>
<tr><td>AT</td><td>0.3038</td><td>0.3038</td><td>1.0533</td><td>0.2793 *</td><td>0.7933</td><td>0.7933</td><td>0.2963</td><td>0.2963</td><td>0.3956</td><td>0.3956</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The means and SDs are not round.** The pairs that reproduce a row's cells at 4 decimals form a narrow
   range (for example D5: mean 0.696340-0.696346, SD 0.180642-0.180655). None of the five rows has a pair with at most 4
   decimals; the roundest pairs need 5 decimals (D1, D3, D8, D11) or 6 (D5). D3's mean is 1.0.
2. **The cells' own means and SDs differ from the parameters.** The published sample mean and SD are, for D1, 0.17570 and
   0.09232 against 0.17571 and 0.10556; for D5, 0.75469 and 0.14440 against 0.69634 and 0.180648. D1's mean is
   close, D5's is not.
3. **The 15th D3 cell.** Published 1.0533; the draw gives 0.2793. The 15 published D3 cells have mean 0.99987; 15 minus the sum of the
   first 14 is 1.0553, which differs from 1.0533 by 0.0020. The rows after it match exactly.
4. **Day means (MAP2 / Nestin / CatB).** D1 0.2121 / 0.7110 / 0.1757; D3 1.0264 / 1.0416 / 0.9999; D5 0.8739 / 0.1886 / 0.7547;
   D8 0.9478 / 0.2889 / 0.3264; D11 0.8134 / 0.1611 / 0.3899. All three markers are near 1 on D3. The CatB mean on D1 (0.1757) is
   the lowest of the five days.
5. **MAP2 and Nestin rows are not on the seed-42 streams.** Over 20,000 positions the best correlation of any of the ten rows with
   consecutive normal or uniform draws is 0.90 and 0.92, the size expected by chance for 15 points; the CatB rows give 1.0000.
   `rngdetect screen` on these ten rows (`screen/map2_nestin_rows.csv`, output in `screen/out/`) found no match.
6. **Other Fig. 2 statistics recompute.** The Fig. 2D t test (t = 59.81, df = 6) and the Fig. 2B mean differences in the sheet are
   reproduced from the sheet's cells. The sheet gives no statistics for Fig. 2H.

## Not explained

- **The 1,260 draws before D1.** They are not in the Fig. 2H table. Screening the whole workbook (`screen/out_workbook/`) gives five hits, all seed 42 `numpy_legacy:normal:even`, at stream offsets 1260, 1275, 1290, 1305 and 1320 (the five CatB rows); no other block of any sheet matched.
- **The MAP2 and Nestin rows**, and all other sheets, are not reproduced by any generator in the index (observation 5; `screen/`).
- **AT32.** A hand edit, a different calculation, or a normalisation of the D3 row to a mean of 1 would each be consistent; none is shown.
- **Where the means and SDs come from.** They may be summary statistics of other data, or values chosen by the author of a script.
- **What the cells are.** They are presented as fluorescent-density quantification. Their agreement with a generator does not show
  whether any underlying measurement exists.

## Open checks

- Compare with the raw image quantification, if the authors have it. The legend does not say which cells come from which of the "three
  independent experiments", so how 15 values per day and marker arise is unclear.
- Compare the Fig. 2H bar heights and error bars in the published figure with the rows (not done here).
- No earlier version (preprint, thesis) was found with a web search for the title; the search was brief.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 42003_2025_8508_MOESM3_ESM.xlsx [Fig.2], row 'D1' | `np.random.seed(42)`, then `np.random.normal(0.17571, 0.10556, 1275)` | — | 1260–1274 | 15 of 15 |
| F1B2 | 42003_2025_8508_MOESM3_ESM.xlsx [Fig.2], row 'D5' | `np.random.seed(42)`, then `np.random.normal(0.696343, 0.180648, 1305)` | — | 1290–1304 | 15 of 15 |
| F1B3 | 42003_2025_8508_MOESM3_ESM.xlsx [Fig.2], row 'D8' | `np.random.seed(42)`, then `np.random.normal(0.32685, 0.16335, 1320)` | — | 1305–1319 | 15 of 15 |
| F1B4 | 42003_2025_8508_MOESM3_ESM.xlsx [Fig.2], row 'D11' | `np.random.seed(42)`, then `np.random.normal(0.37645, 0.12854, 1335)` | — | 1320–1334 | 15 of 15 |
| F1B5 | 42003_2025_8508_MOESM3_ESM.xlsx [Fig.2], row 'D3' | `np.random.seed(42)`, then `np.random.normal(1, 0.33478, 1289)` | — | 1275–1288 | 14 of 14 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `fig2h.csv` | the Fig. 2H table (MAP2, Nestin, CatB; days D1-D11), transcribed from the supplementary workbook |
| `replay.py` | regenerates the CatB cells with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | consistency checks: parameter ranges, sample statistics, the 15th D3 cell, other markers, other panels |
| `compare.csv` | published, generated and difference for each CatB cell |
| `screen/` | the `rngdetect screen` inputs and outputs for the MAP2 and Nestin rows and for the whole workbook |
| `requirements.txt` | `numpy`, `scipy`, `openpyxl` |
| `sources/` | the supplementary workbook and the article XML (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported by the following grants: Beijing Life Science Academy (BLSA) 2024300CD0080 and 2023000CB0010, Alzheimer’s Disease Pathogenesis and Drug Development Innovation Team, Innovation Team Project of Guangdong General Colleges and Universities (Natural Science) 2024KCXTD016, National Natural Science Foundation of China grant 32070954, Chunhui project of Ministry of Education of the People’s Republic of China HZKY20220041, and Key Science and Technology Research Program of Hebei Provincial Health Commission Grant ZF2024142."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
