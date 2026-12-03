from Researchscript import Yallop_qtest

import pandas as pd 

Datasets = ["2nd dataset (evening only).csv"]
trace = pd.read_csv("2nd dataset - trace.csv")

def feeder(value):
    result = Yallop_qtest(value["longitude"],value["latitude"],value["date"])
    return result

for Dataset in Datasets:
    df = pd.read_csv(Dataset)
    if Dataset == "2nd dataset (evening only).csv":
        df = df.merge(trace[["id","method", "includes_Yallop"]], on="id", how="left")
    df[["qscore", "ARCL"]] = df.apply(feeder, axis=1, result_type="expand")
    df.to_csv(Dataset.replace(".csv", "_evaluated.csv"), index=False)
