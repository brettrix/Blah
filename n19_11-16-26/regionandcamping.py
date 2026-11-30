import pandas as pd

park_info = pd.read_csv("n19_11-16-26/national_parks_sample2.csv")

#Find every park in the southeast region that offers camping.
#Display the park name, state, estimated visitors, and trail miles
#(Use a .loc)

southeast_camping = park_info.loc[(park_info["Region"] == "Southeast") & (park_info["CampingAvailable"] == "Yes"), 
                                  ["Park", "StateOrStates", "AnnualVisitorsThousands", "TrailMiles"]]

print(southeast_camping)

#vvvvv  Another solution (using variables)  vvvvv

#southeast = park_info["Region"] == "Southeast"
#camping = park_info["CampingAvailable"] == "Yes"

#southeast_camping = park_info.loc[southeast & camping,
#                                 ["Park", "StateOrStates", "AnnualVisitorsThousands", "TrailMiles"]]