import sqlite3
import pandas as pd

RAW = "raw_delays.csv"
DB = "dq.db"

df = pd.read_csv(RAW)
df = df.rename(columns={
    "Date": "date",
    "Line": "route",
    "Min Delay": "delay_min",
    "Code": "incident",
    "Station": "Location"
})
total = len(df)
df["reason"] = ""

def flag(mask, why):
    df.loc[mask & (df["reason"] == ""), "reason"] = why

# schema / null / type checks
flag(df["route"].isna(), "missing route")
df["date"] = pd.to_datetime(df["date"], errors="coerce")
flag(df["date"].isna(), "bad date")
df["delay_min"] = pd.to_numeric(df["delay_min"], errors="coerce")
flag(df["delay_min"].isna(), "bad delay value")

# duplicates
flag(df.duplicated(subset=["date", "Time", "route", "Location", "delay_min", "incident"]), "duplicate")

# impossible delays (over 5 hours) count as bad data
flag(df["delay_min"] > 300, "outlier delay")

bad = df[df["reason"] != ""].copy()
good = df[df["reason"] == ""].drop(columns="reason").copy()

# daily anomaly check (z-score on daily average delay)
daily = good.groupby("date")["delay_min"].mean().reset_index(name="avg_delay")
daily["z"] = (daily["avg_delay"] - daily["avg_delay"].mean()) / daily["avg_delay"].std()
daily["anomaly"] = (daily["z"].abs() > 3).astype(int)

# report numbers
report = bad["reason"].value_counts().rename_axis("check").reset_index(name="rows")
summary = pd.DataFrame([
    ["total_rows", total],
    ["clean_rows", len(good)],
    ["rejected_rows", len(bad)],
    ["anomaly_days", int(daily["anomaly"].sum())],
], columns=["metric", "value"])

# load into sql
for t in (good, bad, daily):
    t["date"] = t["date"].dt.strftime("%Y-%m-%d") if t["date"].notna().any() else t["date"]
con = sqlite3.connect(DB)
good.to_sql("delays", con, if_exists="replace", index=False)
bad.to_sql("rejected", con, if_exists="replace", index=False)
daily.to_sql("daily", con, if_exists="replace", index=False)
report.to_sql("checks", con, if_exists="replace", index=False)
summary.to_sql("summary", con, if_exists="replace", index=False)
con.close()

print(summary.to_string(index=False))
print(report.to_string(index=False))
