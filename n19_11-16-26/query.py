import pandas as pd

park_info = pd.read_csv("n19_11-16-26/national_parks_sample2.csv")

#Find Everglades National Park. Display its name, region, trail miles.
#Use a query.

result = park_info.query('Park == "Everglades"')[["Park", "Region", "TrailMiles"]]

print(result)

#You can do this instead:

result = park_info.query('Park == "Everglades"')

print(result[["Park", "Region", "TrailMiles"]])