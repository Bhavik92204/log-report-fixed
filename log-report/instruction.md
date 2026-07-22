There is an Apache-style access log at `/app/access.log`. Each non-empty line is one HTTP request in common log format: it begins with the client IP address and contains a quoted request section like `"GET /index.html HTTP/1.1"`.

Analyze the log and write a JSON summary report to `/app/report.json`. The report must be a single JSON object with exactly three keys: `total_requests`, `unique_ips`, and `top_path`.

Success criteria:

1. `/app/report.json` exists and is valid JSON containing exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log (e.g. `/index.html` style path, not the full URL or HTTP method).
