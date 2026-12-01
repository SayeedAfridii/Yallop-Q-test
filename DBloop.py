from Researchscript import Yallop_qtest

import pandas as pd 

Datasets = ["1st dataset.csv", "2nd dataset.csv"]

for Dataset in Datasets:
    df = pd.readcsv(Dataset)