import csv, gzip
from collections import defaultdict

days = defaultdict(dict)
with gzip.open("inputs/pairs.csv.gz", "rt") as file:
    for row in csv.DictReader(file):
        day, hour = row["dubai_hour"].split("T")
        days[day][hour] = int(row["dxb_tenths"]) - int(row["dwc_tenths"])

for early, late in [("06", "14"), ("06", "13"), ("06", "15")]:
    valid = [v for v in days.values() if early in v and late in v]
    changes = sum(v[early] > 0 and v[late] < 0 for v in valid)
    print(early, late, changes, "of", len(valid), f"{changes/len(valid):.2%}")
    if late == "14":
        assert (changes, len(valid)) == (1994, 3584)
