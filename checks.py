"""Consistency checks on Fig. 2H that need no replay: (python checks.py; needs numpy, scipy, and
sources/42003_2025_8508_MOESM3_ESM.xlsx for check 6 only).

1. Which (mean, sd) pairs reproduce each day's CatB cells, and how round they are.
2. Published sample mean and SD against the generating parameters.
3. The 15th D3 cell.
4. Day means of the three markers.
5. MAP2 and Nestin cells against the same stream (any offset).
6. Statistics reported for other Fig. 2 panels, recomputed from the workbook.
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 15
rows = {r['day']: r for r in csv.DictReader(open(HERE / 'fig2h.csv', encoding='utf-8'))}
days = ['D1', 'D3', 'D5', 'D8', 'D11']
OFFSET = {'D1': 1260, 'D3': 1275, 'D5': 1290, 'D8': 1305, 'D11': 1320}
NCELLS = {'D1': 15, 'D3': 14, 'D5': 15, 'D8': 15, 'D11': 15}


def vals(day, marker):
    return np.array([float(rows[day][f'{marker}_{i}']) for i in range(1, N + 1)])


z = np.random.RandomState(42).standard_normal(1400)

print('1. (mean, sd) pairs that reproduce every claimed CatB cell of a day at 4 decimals')
feasible = {}
for day in days:
    n = NCELLS[day]
    v, zz = vals(day, 'CatB')[:n], z[OFFSET[day]:OFFSET[day] + n]
    b0, a0 = np.polyfit(zz, v, 1)
    A = np.round(np.arange(a0 - 4e-4, a0 + 4e-4, 1e-6), 6)
    B = np.round(np.arange(b0 - 4e-4, b0 + 4e-4, 1e-6), 6)
    P = A[:, None, None] + B[None, :, None] * zz[None, None, :]
    ok = np.all(np.abs(P - v) <= 5e-5 + 1e-12, axis=2)
    ia, ib = np.nonzero(ok)
    a_ok, b_ok = A[ia], B[ib]
    feasible[day] = (a_ok, b_ok)
    # fewest decimals among feasible pairs
    dec = lambda x: max(len(f'{x:.6f}'.rstrip('0').split('.')[1]), 0)
    best = min(zip(a_ok, b_ok), key=lambda p: (max(dec(p[0]), dec(p[1])), dec(p[0]) + dec(p[1])))
    print(f'   {day}: mean {a_ok.min():.6f}..{a_ok.max():.6f}, sd {b_ok.min():.6f}..{b_ok.max():.6f}; '
          f'{len(a_ok)} pairs on a 1e-6 grid; roundest pair ({best[0]:g}, {best[1]:g}) ({max(dec(best[0]), dec(best[1]))} decimals)')
any4 = [d for d in days if any(max(len(f'{a:.6f}'.rstrip('0').split('.')[1]), len(f'{b:.6f}'.rstrip('0').split('.')[1])) <= 4
                               for a, b in zip(*feasible[d]))]
print(f'   days with a feasible pair of at most 4 decimals: {any4 if any4 else "none"}')

print('\n2. Published sample mean and SD (n = claimed cells) against the generating parameters')
for day, (a, b) in zip(days, [(0.17571, 0.10556), (1.0, 0.33478), (0.69634, 0.180648), (0.32685, 0.16335), (0.37645, 0.12854)]):
    v = vals(day, 'CatB')[:NCELLS[day]]
    print(f'   {day}: parameters mean {a}, sd {b}; sample mean {v.mean():.5f}, sample sd {v.std(ddof=1):.5f}')

print('\n3. The 15th D3 CatB cell (stream position 1289)')
v = vals('D3', 'CatB')
g15 = 1.0 + 0.33478 * z[1289]
print(f'   published {v[14]}; the draw gives {g15:.4f} (z = {z[1289]:.4f}); difference {v[14] - g15:.4f}')
print(f'   sum of the first 14 published cells {v[:14].sum():.4f}; 15 - that sum = {15 - v[:14].sum():.4f}')
print(f'   mean of all 15 published cells {v.mean():.5f}; mean of the first 14 {v[:14].mean():.5f}')
print('   D5 starts at position 1290, so position 1289 was consumed between the D3 and D5 blocks.')

print('\n4. Day means of the three markers (15 cells each; the sheet row is the day)')
print('   day   MAP2     Nestin   CatB')
for day in days:
    print(f'   {day:<4}  {vals(day, "MAP2").mean():.4f}   {vals(day, "Nestin").mean():.4f}   {vals(day, "CatB").mean():.4f}')

print('\n5. MAP2 and Nestin rows against the seed-42 streams (best |r| of 15 consecutive draws, offsets 0-19984)')
from numpy.lib.stride_tricks import sliding_window_view as sw
rs = np.random.RandomState(42)
zs = rs.standard_normal(20000)
us = np.random.RandomState(42).random_sample(20000)
for name, s in (('normal', zs), ('uniform', us)):
    best = 0.0
    for day in days:
        for m in ('MAP2', 'Nestin'):
            v = vals(day, m)
            W = sw(s, N)
            Wc = W - W.mean(1, keepdims=True)
            vc = v - v.mean()
            r = np.abs(Wc @ vc) / np.sqrt((Wc ** 2).sum(1) * (vc ** 2).sum())
            best = max(best, r.max())
    print(f'   seed 42, {name}: highest |r| over the 10 rows is {best:.3f} (an exact affine match would be 1.000)')
for day in days:
    v = vals(day, 'CatB')
    zz = z[OFFSET[day]:OFFSET[day] + N]
    print(f'   CatB {day} against seed-42 normal draws at offset {OFFSET[day]}: r = {np.corrcoef(v, zz)[0, 1]:.4f}'
          + ('  (14 claimed cells only: r = %.4f)' % np.corrcoef(v[:14], zz[:14])[0, 1] if day == 'D3' else ''))

print('\n6. Statistics in the workbook for other Fig. 2 panels, recomputed')
wbp = HERE / 'sources' / '42003_2025_8508_MOESM3_ESM.xlsx'
if wbp.exists():
    import openpyxl
    from scipy import stats
    ws = openpyxl.load_workbook(wbp, data_only=True)['Fig.2']
    a = [ws.cell(r, 1).value for r in range(17, 21)]
    b = [ws.cell(r, 2).value for r in range(17, 21)]
    t = stats.ttest_ind(a, b)
    print(f'   Fig. 2D unpaired t test (sheet: t=59.81, df=6): t = {t.statistic:.2f}, df = 6')
    cols = [[ws.cell(r, c).value for r in range(3, 7)] for c in range(1, 6)]
    print('   Fig. 2B mean differences None vs Pepstatin, Z-FF-FMK, CA-074, CA-074Me (sheet: 3.2, 1.375, 0.825, 38.25): '
          + ', '.join(f'{np.mean(cols[0]) - np.mean(c):.3f}' for c in cols[1:]))
    print('   These panels were not flagged; the sheet reports no statistics for the Fig. 2H cells.')
else:
    print('   skipped: sources/42003_2025_8508_MOESM3_ESM.xlsx not present')
