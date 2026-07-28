import csv 
from collections import defaultdict
import json
import argparse

atack_count = defaultdict(int)
port_count = defaultdict(int)

parser = argparse.ArgumentParser(description="Network Log Analysis Tool")
parser.add_argument("--file", required=True, help="Path to the CSV log file")
args = parser.parse_args()

try:
    with open(args.file , mode="r") as file:
        csvreader = csv.reader(file)
        header = next(csvreader)
        print(header)

        for row in csvreader:
            if row[9] == "1":
                atack_count[row[1]] += 1
                port_count[row[3]] += 1

except FileNotFoundError as e:
    print("ERROR: Please check the file path.") 
    print("Message of the python", e)
    exit()

sorted_atack_count = sorted(atack_count.items(), key = lambda x: x[1] , reverse=True)
most_5_atack = sorted_atack_count[:5]
sorted_port_count = sorted(port_count.items(), key = lambda x: x[1], reverse= True)
most_3_port = sorted_port_count[:3]

for order, (port, count) in enumerate(most_3_port, 1):
    print(f"{order}. Port: {port} | Count: {count}")

print()

for order, (source_ip, count) in enumerate(most_5_atack, 1):
    print(f"{order}. Source IP: {source_ip} | Count : {count}")

try:
    with open("write.json", "w") as f:
        result = {"Top_5_IPs" : dict(most_5_atack), "Top_3_port" : dict(most_3_port)}
        json.dump(result, f, indent= 4)
        
except FileNotFoundError as e:
    print("ERROR: Please check the file path.")
    print("Message of the python", e)
