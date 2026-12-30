# Programs

Python 3.9+; standard library only. No network connection is needed. Run with assertions enabled (do not use `-O`).

- `Reiner-RMM-check.py`: exact companion program from the manuscript supplement. `numbers(b,n)` enumerates nontrivial examples; `families(b)` implements the eventual-family criterion; `tail(b,n,F)` constructs the eventual candidates. The last two functions have a general guarantee only for n≥2b+2. The script checks manuscript examples and tables and regenerates `Reiner-RMM-periods.csv` beside the script.
- `export_data.py`: exports detailed families and small decimal examples into `../data/`. It checks each representative family sample against every block test and compares exported families with the period summary. It uses the same enumerator, so this is a reproducibility check rather than an independent proof.

From the repository root:

```sh
python3 code/Reiner-RMM-check.py
python3 code/export_data.py
```

The generated summary is `code/Reiner-RMM-periods.csv`; it should match `data/periods-b2-100.csv`. The manuscript's table-audit helper is included in the submission supplement rather than this public-data bundle, because it needs the manuscript TeX file and is only a transcription check. All substantive enumeration functions are included here.

Example interactive use from Python (hyphens in the filename make ordinary import syntax unsuitable):

```python
import runpy
r = runpy.run_path('code/Reiner-RMM-check.py')
print(r['numbers'](10, 4))
print(r['families'](10))
```
