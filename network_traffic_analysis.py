import matplotlib.pyplot as plt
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

summary.to_csv("protocol_summary.csv", index=False)

protocol_counts = df["protocol"].value_counts()

plt.figure(figsize=(8, 5))
protocol_counts.plot(kind="bar")

plt.title("Network Traffic Protocol Distribution")
plt.xlabel("Protocol")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("protocol_chart.png")

print("\nProtocol chart saved successfully!")

print("\nProtocol Summary:")
print(summary)

print("\nProtocol summary saved successfully!")

print("\nAnalysis completed!")
