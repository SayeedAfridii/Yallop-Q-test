from Researchscript.py import parse_date(value)
from Researchscript.py import Yallop_qtest
from Researchscript.py import main()

import pandas as pd 

Datasets = ["1st dataset.csv", "2nd dataset.csv"]

for Dataset in Datasets:
    df = pd.readcsv(Dataset)