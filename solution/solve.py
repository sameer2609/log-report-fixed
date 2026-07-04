import json
import re
from collections import Counter

paths, ips, total = Counter(), set(), 0
with open("/app/access.log", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(\S+)\s+HTTP/[^"\s]+"', line)
        if match:
            paths[match.group(1)] += 1

with open("/app/report.json", "w", encoding="utf-8") as out:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": paths.most_common(1)[0][0],
        },
        out,
        separators=(",", ":"),
    )
    out.write("\n")

print("wrote /app/report.json")
