# Datasets

Bundled real-world / realistic data used by the Python training notebooks.

| File | Used in | Description |
|------|---------|-------------|
| `poem.txt` | Session 1 (File handling) | Short multi-line text for read/write demos. |
| `scores.csv` | Session 1 (CSV demo) | 12 student scores. |
| `sensor_readings.csv` | Session 1 (Final assessment) | ~2,800 timestamped temperature and pressure readings, with three deliberately malformed rows so your exception-handling code has something to catch. |
| `alice.txt` | Session 2 (Generators) | Public-domain excerpt from *Alice in Wonderland*, repeated 3x — long enough that lazy line-by-line processing matters. |
| `server.log` | Session 2 (Pipelines) | 500 synthetic HTTP access-log entries (tab-separated). |
| `sales.csv` | Session 3 (NumPy & Pandas) | 365 days of synthetic sales orders across 4 regions and 5 products. Some `Quantity` values are intentionally missing. |
| `managers.csv` | Session 3 (Merge demo) | Lookup table mapping each region to its manager and country. |
| `iris.csv` | Session 4 | Classic Iris flowers dataset (from sklearn). |
| `iris_with_species.csv` | Session 4 | Same as `iris.csv` but with the target as the readable species name. |
| `wine.csv` | Session 4 | Wine chemical analysis dataset (from sklearn, 178 samples, 13 features, 3 classes). |
| `breast_cancer.csv` | Session 4 | Wisconsin Breast Cancer dataset (from sklearn, 569 samples, 30 features, binary). |
| `diabetes.csv` | Session 4 | Diabetes progression regression dataset (from sklearn). |
| `heart_disease.csv` | Session 4 (Final assessment) | Heart-disease-style classification dataset — same shape and column names as the UCI Cleveland heart-disease set, with a few NaNs in `chol` and `trestbps` so the cleaning step has work to do. Swap in the real `heart.csv` from UCI when you have internet access — the column names match. |

## How to load any file in a notebook

```python
import pandas as pd
df = pd.read_csv("datasets/sales.csv", parse_dates=["Date"])
df.head()
```

If the notebook lives **next to** the `datasets/` folder, that path works out of the box. Otherwise adjust the prefix to match your project layout.
