"""Regenerate the CatB values of Fig. 2H (supplementary workbook sheet 'Fig.2', cells AF31:AT35)
with NumPy's legacy seeded generator and compare every cell with the published value.

    np.random.seed(42)
    skip the first 1260 normal draws
    for each day: np.random.normal(mean, sd, 15)

Writes compare.csv. Exits non-zero unless every claimed cell equals the generator's output
rounded to the 4 decimals printed in the workbook (|published - generated| <= 5e-5).
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

SEED = 42
SKIP = 1260                      # normal draws before the first block
# (day, mean, sd): one np.random.normal(mean, sd, 15) call per day, in this order
BLOCKS = [('D1', 0.17571, 0.10556),
          ('D3', 1.0, 0.33478),
          ('D5', 0.69634, 0.180648),
          ('D8', 0.32685, 0.16335),
          ('D11', 0.37645, 0.12854)]
N = 15
HALF_STEP = 5e-5                 # values are printed to 4 decimals
NOT_CLAIMED = {('D3', 15)}       # the 15th D3 cell does not equal its draw (see README, "Not explained")

rs = np.random.RandomState(SEED)
rs.normal(0.0, 1.0, SKIP)
generated = {day: rs.normal(mean, sd, N) for day, mean, sd in BLOCKS}

published = {}
with open(HERE / 'fig2h.csv', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        published[row['day']] = [float(row[f'CatB_{i}']) for i in range(1, N + 1)]

fields = ['day']
for i in range(1, N + 1):
    fields += [f'CatB_{i}_published', f'CatB_{i}_generated', f'CatB_{i}_diff']
out = []
n_ok = n_claimed = 0
for day, _, _ in BLOCKS:
    rec = {'day': day}
    ok_day = claimed_day = 0
    for i in range(1, N + 1):
        pub, gen = published[day][i - 1], float(generated[day][i - 1])
        d = pub - gen
        rec[f'CatB_{i}_published'] = repr(pub)
        rec[f'CatB_{i}_generated'] = repr(gen)
        rec[f'CatB_{i}_diff'] = '0' if d == 0 else f'{d:.2e}'
        if (day, i) in NOT_CLAIMED:
            continue
        claimed_day += 1
        ok_day += abs(d) <= HALF_STEP + 1e-12
    out.append(rec)
    n_ok += ok_day
    n_claimed += claimed_day
    print(f'{day}: {ok_day} of {claimed_day} claimed cells reproduced')

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fields)
    w.writeheader()
    w.writerows(out)

gen_d3_15, pub_d3_15 = float(generated['D3'][14]), published['D3'][14]
print(f'D3 CatB_15 (not claimed): published {pub_d3_15}, generated {gen_d3_15:.6f}')
print(f'\n{n_ok} of {n_claimed} claimed cells reproduced (75 CatB cells in the table; 1 not claimed).')
sys.exit(0 if n_ok == n_claimed else 1)
