import pandas as pd

Data = pd.read_csv("2nd dataset (evening only)_no_yallop.csv")

arcl = Data[(Data['ARCL'] >= 7.5) & (Data['ARCL'] <= 9.4)]

arcl.to_csv("2nd dataset(no evening)_(arclfiltered).csv", index= False)
