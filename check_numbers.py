import pandas as pd
from glob import glob
from sklearn.metrics import f1_score

for path in sorted(glob("results/*_seed*.csv")):
    t = pd.read_csv(path)
    f1 = f1_score(t["label"], t["pred"], average="macro")
    acc = (t["label"] == t["pred"]).mean()
    print(f"{path}  macro-F1 {f1:.4f}  accuracy {acc:.4f}")
