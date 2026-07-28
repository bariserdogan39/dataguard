import pandas as pd
import argparse
import json

parser = argparse.ArgumentParser(description="Network Log Analysis Tool")
parser.add_argument("--file", required=True, help="Path to the CSV log file")
args = parser.parse_args()

df = pd.read_csv(args.file)
print(df.info())

intr = df[df["Intrusion"] == 1]

top_5_atacks = intr["Source_IP"].value_counts().head(5)
print(top_5_atacks)

top_3_ports = intr["Port"].value_counts().head(3)
print(top_3_ports)


try:
    with open("write.json", "w") as f:
        result = {
            "Top_5_Atack": top_5_atacks.to_dict(),
            "Top_3_ports": top_3_ports.to_dict()
            }
        json.dump(result, f, indent=4)
except FileNotFoundError as e:
    print("ERROR: Please check the file path.")
    print("Message of the python", e)