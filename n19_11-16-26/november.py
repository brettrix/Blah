import pandas as pd

park_info = pd.read_csv("n19_11-16-26/national_parks_sample2.csv")

parkloc = park_info.loc[4]
#find and return row by criteria (I want all rows that have *this* label)
parkiloc = park_info.iloc[4]
#find and return row by number (I want row 3)

print(parkloc)
print(parkiloc)


parkloc2 = park_info.loc[park_info["StateOrStates"] == "Utah"]

print(parkloc2)