# makes a messy sample file like a transit delays dataset
import random
import pandas as pd

random.seed(1)
routes = ["501 Queen", "504 King", "505 Dundas", "510 Spadina", "512 St Clair"]
incidents = ["Mechanical", "Security", "Diversion", "Operator", "Weather"]
rows = []
for d in pd.date_range("2026-01-01", "2026-03-31"):
    for _ in range(random.randint(15, 30)):
        delay = max(0, int(random.gauss(8, 4)))
        rows.append([d.strftime("%Y-%m-%d"), random.choice(routes), delay, random.choice(incidents)])

# spike day so the anomaly check has something to catch
for _ in range(25):
    rows.append(["2026-02-14", random.choice(routes), random.randint(40, 90), "Weather"])

df = pd.DataFrame(rows, columns=["date", "route", "delay_min", "incident"])

# add dirty stuff
df = pd.concat([df, df.sample(40, random_state=2)])                 # duplicates
df.loc[df.sample(30, random_state=3).index, "route"] = None          # missing route
df["delay_min"] = df["delay_min"].astype(object)
df.loc[df.sample(20, random_state=4).index, "delay_min"] = "n/a"    # bad type
df.loc[df.sample(15, random_state=5).index, "date"] = "2026-13-45"  # bad date
df.loc[df.sample(10, random_state=6).index, "delay_min"] = 5000     # crazy outlier
df.sample(frac=1, random_state=7).to_csv("raw_delays.csv", index=False)
print("raw_delays.csv rows:", len(df))
