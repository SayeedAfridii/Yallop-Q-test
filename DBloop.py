from Researchscript import Yallop_qtest

import pandas as pd 

Datasets = ["2nd dataset - trace.csv", "2nd dataset (evening only).csv"]

def feeder(value):
    result = Yallop_qtest(value["longitude"],value["latitude"],value["date"])
    return result

for Dataset in Datasets:
    df = pd.read_csv(Dataset)
    df[["qscore", "ARCL"]] = df.apply(feeder, axis=1, result_type="expand")
    df.to_csv(Dataset.replace(".csv", "_evaluated.csv"), index = False)
