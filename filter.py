import pandas as pd

data = pd.read_csv('2nd dataset (evening only)_evaluated.csv')

new = data[data["includes_Yallop"] == False].drop(columns="includes_Yallop")

new.to_csv('2nd dataset (evening only)_no_yallop.csv', index=False)