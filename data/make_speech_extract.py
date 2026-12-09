# How data/fed_speeches_1996_2023.csv.xz was made from the full CBS file (183 MB, too large for GitHub).
# Source: Campiglio et al., Central Bank Speeches (CBS) dataset v1.0, file CBS_dataset_v1_0_filtered.csv.
import pandas as pd

cbs = pd.read_csv("CBS_dataset_v1_0_filtered.csv", low_memory=False)
us = cbs[(cbs["Country"] == "USA") & pd.to_datetime(cbs["Date"]).between("1996-01-01", "2023-12-31")]
columns = ["Date", "Authorname", "Role", "CentralBank", "Country", "Title", "URL", "text"]
us[columns].to_csv("fed_speeches_1996_2023.csv.xz", index=False)
print(len(cbs), "speeches in the CBS file;", (cbs["Country"] == "USA").sum(), "US;", len(us), "US 1996-2023")
