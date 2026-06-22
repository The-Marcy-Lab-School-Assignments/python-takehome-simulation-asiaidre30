import csv
 
rows = []
 
with open('nyc_311_requests.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)
 
# --- Part 1 ---
 
# Q1: Open requests
open_count = 0
for row in rows:
    if row['resolution_status'] == 'Open':
        open_count += 1
 
# Q2: Most common complaint type
complaint_counts = {}
for row in rows:
    complaint = row['complaint_type']
    if complaint not in complaint_counts:
        complaint_counts[complaint] = 0
    complaint_counts[complaint] += 1
 
most_common_complaint = max(complaint_counts, key=lambda c: complaint_counts[c])
 
# Q3: Requests per borough (alphabetical)
borough_counts = {}
for row in rows:
    borough = row['borough']
    if borough not in borough_counts:
        borough_counts[borough] = 0
    borough_counts[borough] += 1
 
# --- Part 2 ---
 
# Q4: Requests by complaint type (highest to lowest)
sorted_complaints = sorted(complaint_counts.items(), key=lambda x: x[1], reverse=True)
 
# Q5: Borough with most open requests
borough_open_counts = {}
for row in rows:
    if row['resolution_status'] == 'Open':
        borough = row['borough']
        if borough not in borough_open_counts:
            borough_open_counts[borough] = 0
        borough_open_counts[borough] += 1
 
most_open_borough = max(borough_open_counts, key=lambda b: borough_open_counts[b])
 
# Q6: Closure rate by borough (alphabetical)
borough_closed_counts = {}
for row in rows:
    if row['resolution_status'] == 'Closed':
        borough = row['borough']
        if borough not in borough_closed_counts:
            borough_closed_counts[borough] = 0
        borough_closed_counts[borough] += 1
 
# Q7: Top 3 boroughs by total requests (ties broken alphabetically)
sorted_boroughs_by_total = sorted(borough_counts.items(), key=lambda x: (-x[1], x[0]))
top_3 = sorted_boroughs_by_total[:3]
 
# --- Build output ---
lines = []
 
lines.append(f"Open requests: {open_count}")
lines.append("")
lines.append(f"Most common complaint type: {most_common_complaint} ({complaint_counts[most_common_complaint]} requests)")
lines.append("")
lines.append("Requests per borough:")
for borough in sorted(borough_counts):
    lines.append(f"- {borough}: {borough_counts[borough]}")
lines.append("")
lines.append("Requests by complaint type:")
for complaint, count in sorted_complaints:
    lines.append(f"- {complaint}: {count}")
lines.append("")
lines.append(f"Borough with most open requests: {most_open_borough} ({borough_open_counts[most_open_borough]} open)")
lines.append("")
lines.append("Closure rate by borough:")
for borough in sorted(borough_counts):
    closed = borough_closed_counts.get(borough, 0)
    total = borough_counts[borough]
    rate = (closed / total) * 100
    lines.append(f"- {borough}: {rate:.1f}%")
lines.append("")
lines.append("Top 3 boroughs by total requests:")
for i, (borough, count) in enumerate(top_3, start=1):
    lines.append(f"{i}. {borough} ({count} requests)")
 
output = "\n".join(lines)
 
with open('output.txt', 'w') as f:
    f.write(output + "\n")
 
print("Output saved to output.txt")