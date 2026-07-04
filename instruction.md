# Access log report

An Apache-style access log is available at `/app/access.log`. Produce exactly one report file at `/app/report.json`.

Success criteria:

1. `/app/report.json` must exist and must parse as JSON whose top-level value is an object.
2. The JSON object must contain exactly these three keys and no others: `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` must be an integer equal to the number of non-empty lines in `/app/access.log`.
4. `unique_ips` must be an integer equal to the number of distinct client IP addresses, where the client IP address is the first whitespace-delimited token of each non-empty log line.
5. `top_path` must be a string equal to the request path that appears most often in the quoted HTTP request portion of the log lines. For example, the path in `"GET /index.html HTTP/1.1"` is `/index.html`. The provided input has a single most frequent path.

Do not write explanatory text into `/app/report.json` or create an alternate output path.
