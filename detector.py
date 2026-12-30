from collections import defaultdict

WINDOW = 10
THRESHOLD = 5

traffic = defaultdict(int)

with open("traffic.log") as file:
    for line in file:
        timestamp, ip, path = line.strip().split(",")

        bucket = int(timestamp) // WINDOW
        key = (bucket, ip)
        traffic[key] += 1

print("=== CHEF TRAFFIC DETECTOR ===")

for (bucket, ip), count in sorted(traffic.items()):
    if count >= THRESHOLD:
        print(f"[WARNING] {ip}: {count} requests")
    else:
        print(f"[NORMAL] {ip}: {count} requests")

print("=== ANALYSIS COMPLETE ===")
