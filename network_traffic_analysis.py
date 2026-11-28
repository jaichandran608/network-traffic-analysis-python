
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

print("\nAnalysis completed!")
