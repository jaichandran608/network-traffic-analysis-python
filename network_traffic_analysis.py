
import pandas as pd

df = pd.read_csv("network_traffic_sample.csv")

print("NETWORK TRAFFIC ANALYSIS")
print("------------------------")

print("Total records:", len(df))
print("Total bytes:", df["bytes"].sum())
print("Average packets:", df["packets"].mean())

print("\nProtocol Distribution:")
print(df["protocol"].value_counts())

unusual = df[df["packets"] > 25]

print("\nRecords with more than 25 packets:")
print(unusual)

summary = df.groupby("protocol").agg(
    total_records=("protocol", "count"),
    average_packets=("packets", "mean"),
    total_bytes=("bytes", "sum")
)

summary.to_csv("protocol_summary.csv")

print("\nProtocol Summary:")
print(summary)

print("\nProtocol summary saved successfully!")

print("\nAnalysis completed!")
