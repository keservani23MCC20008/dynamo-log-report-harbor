An Apache-style access log is provided at `/app/access.log`. Each line is one
HTTP request in the Common Log Format, for example:

    192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

Parse the log and write a summary report to `/app/report.json`. The report must
be a single JSON object with **exactly** these three keys:

- `total_requests` (integer): the total number of request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses, where the
  client IP is the first whitespace-separated field of each line.
- `top_path` (string): the request path requested most often, taken from the
  path in the quoted request line (for example `/index.html`).

Example shape only — these values are illustrative, not the answer:

    {"total_requests": 0, "unique_ips": 0, "top_path": "/"}

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. The report is a JSON object whose keys are exactly `total_requests`,
   `unique_ips`, and `top_path`.
3. `total_requests` equals the number of request lines in the log.
4. `unique_ips` equals the number of distinct client IP addresses.
5. `top_path` equals the most frequently requested path.
