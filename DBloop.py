from Researchscript import Yallop_qtest

import pandas as pd 

Datasets = ["1st dataset.csv", "2nd dataset.csv"]

def feeder(value):
    Yallop_qtest(value(longitude),value(latitude),value(date))
    return Yallop_qtest

for Dataset in Datasets:
    df = pd.read_csv(Dataset)
    qscore = df.apply()
