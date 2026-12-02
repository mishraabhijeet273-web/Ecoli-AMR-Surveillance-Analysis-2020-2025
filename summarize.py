from pathlib import Path
import pandas as pd
root = Path(__file__).resolve().parents[1]
d = pd.read_csv(root / "data/Original_Atlas_Export.csv")
d["value"] = pd.to_numeric(d.NumValue, errors="coerce")
assert not d.duplicated(["RegionCode", "Time"]).any()
assert d.value.dropna().between(0, 100).all()
y = d[d.Time.between(2020, 2025)]
s = y.groupby("Time").value.agg(records="size", valid="count", unweighted_mean="mean", median="median")
s["missing"] = s.records - s.valid
s["valid_percent"] = 100 * s.valid / s.records
s["missing_percent"] = 100 * s.missing / s.records
k = y.groupby("RegionCode").value.count()
panel = y[y.RegionCode.isin(k[k == 6].index)]
s["complete_panel_mean"] = panel.groupby("Time").value.mean()
s["complete_panel_n"] = panel.groupby("Time").value.count()
print(s.to_string())
s.to_csv(root / "data/Annual_Atlas_Summary.csv", float_format="%.6f")
